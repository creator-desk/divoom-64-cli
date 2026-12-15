"""yukon-river-ice: River Ice, a design of the Yukon series.

The picture. Dusk on the Yukon River in early winter, seen from the high bank looking upstream. The broad river comes
round a far bend between low snowy hills and runs straight at us, filling the whole foot of the panel, and it is
crowded with pancake ice: round pans of many sizes, white on top, each with a raised pale rim ground up where the
pans knock together, a thin blue side face toward us and a blue shadow on the water. Near pans are big and turn
slowly; farther up the river they shrink and crowd closer, until at the bend they melt into one pale sheet with a
few dark leads. Between the pans the open water is dark blue, streaked rose where it mirrors the sky, and white frost
smoke rises from it in thin leaning wisps that thin out as they climb. Shore ice lines both banks. On the banks stand
dark spruce under snow, tall ones close by at the panel's edges and small ones along the far shore, and behind the
bend lie low hills, pink where the sun has just gone down behind them on the right and blue in their shade. The sky
runs from deep blue overhead, with a few stars, through violet to a low pink glow. No boats, people, signs or animals
on the ice.

Something alive. The whole river moves: the pans drift downstream toward us and turn slowly as they come, the frost
smoke rises and leans, and three ravens fly across, one of them calling with its beak open as it passes.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the river full of pans, smoke rising, the sky quiet. The
pans flow down toward the viewer; two big pans drift together, touch, grind (one turns faster, a ridge of broken
slush heaps up between them and sinks back) and drift apart again. Three ravens come in from the left, cross the
river one after another and leave on the right, the first calling twice. Then the river is as it was at frame 0.

How it is drawn. The river is a flow in perspective: a pan lives at a place across the river (a, from -1 at the left
bank to 1 at the right) and along it (w, 0 at the panel's foot, growing upstream), and its row is H + 33 * R**w, so
each stretch of river one unit of w long looks R times as deep as the one in front of it, and pans grow as they come.
The pans are laid out once in a tile one unit of w long, repeated up the river; in one loop every pan moves exactly
one unit downstream, so it ends where the pan of the next tile began, and the loop joins with nothing appearing or
vanishing. Every effect (a pan's turn, the two pans' nudge, the heap of slush) is a function of where a pan is, not
of the time, so it too repeats tile to tile. The ice moves in 16 crisp states, each shown on a beat's two held frames,
with the beat's single frame a 50/50 blend into the next state; each pan row ends in a pixel half water. So the
sliding ice keeps within the 5% flash check: no pixel's lightness jumps far in one step. Pans are snapped to whole
pixels (no soft edges, which make pillows), and their rims are uneven lumps that turn with them, so a pan's turning
shows without a dark mark that could read as an eye. The frost smoke is a set of soft columns rooted in open water;
their wisps lean downwind (straight wisps under a pan read as table legs) and rise through a texture that repeats
twice a loop. The ravens are hand-drawn sprites (a V seen a
little from below, alternating with a shallow glide), mirrored never rotated.

The face. The clock and the date sit on the still deep-blue sky in a cream and pale gold pair. The hills stay below
row 26 between the side columns, everything that moves stays below row 28 there, and the ravens fly in low past the
dark foot of the left spruce, across the far river and out on the right. The art version raises the hills into a
higher range, and its ravens drop in from above between the tall spruce, swing low over the hills and climb away; no
raven crosses a spruce's thin spire, where it would make a cross.

Ramps: the series' yk_ ramps from aurora_tent.py and warm_snow(), and this design's yk_rivice_water (the open river
at dusk), yk_rivice_pan (pancake ice), yk_rivice_hill (the far hills) and yk_rivice_slush (frazil slush).
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep, noise  # noqa: E402

SLUG = 'yukon-river-ice'
FRAMES, SPEED = 48, 200
META = {"title": "River Ice", "category": "nature",
        "description": "Round pans of ice drift down the wide Yukon River at dusk, frost smoke rising from the dark "
                       "water between them and ravens calling overhead. #yukon #riverice #pixelart"}
TEXT = ('#FFF6E2', '#FFD596')

# ---- the Yukon series' light (from aurora_tent.py): blue polar twilight, pink low sun on snow, the aurora's green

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
    # the open river at dusk: near-black blue in the near water, violet, the rose of the mirrored glow far off
    'yk_rivice_water': pk.make_ramp(['#080C2E', '#111A4A', '#1C2866', '#333A82', '#5E4C96', '#9C669E', '#D888A4',
                                     '#FFB4A8']),
    # pancake ice: a blue side face, lilac tops, a pink-white rim where the last light catches it
    'yk_rivice_pan': pk.make_ramp(['#18245E', '#2E4090', '#5A6CB4', '#8E96CE', '#BCB8E0', '#E2D4EC', '#FFEAF0',
                                   '#FFFAF6']),
    # the far hills under snow in the dusk haze
    'yk_rivice_hill': pk.make_ramp(['#141A4C', '#262C68', '#3E4284', '#5E5A9C', '#8A72AC', '#C08EB4', '#F0B4BC']),
    # frazil slush in the gaps, grey-lilac
    'yk_rivice_slush': pk.make_ramp(['#1E2456', '#343C74', '#525A92', '#7478AE', '#9A9AC6']),
})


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
STATES = BEATS // 2                   # 16 crisp states of the ice a loop


def warm_snow(level):
    """Snow in warm light, from lilac through the low sun's rose to a pale amber: never olive (aurora_tent.py)."""
    if level < 0.5:
        return mix(ramp('yk_snow', 5.0), ramp('yk_pink_sun', 3.8), level * 2)
    return mix(ramp('yk_pink_sun', 3.8), ramp('yk_window', 5.6), (level - 0.5) * 2)


def face_ok(x, y, art):
    """False where the face must not change: x 10-54 above row 28."""
    return art or not (10 <= x <= 54 and y <= 27)


# ---- the sky

def sky_stops():
    """Deep blue overhead, blue and violet behind the clock, a low rose glow over the hills. Both versions."""
    return [(0, ramp('yk_twilight', 3.4)), (10, ramp('yk_twilight', 4.1)), (18, ramp('yk_twilight', 4.7)),
            (24, ramp('yk_twilight', 5.2)), (26, ramp('yk_twilight', 5.6)), (28, ramp('yk_twilight', 6.4)),
            (30, ramp('yk_twilight', 7.0)), (32, ramp('yk_twilight', 8.4)), (63, ramp('yk_twilight', 8.4))]


def sky_colour(y):
    return pk.stops_colour(sky_stops(), y)


SUN_X = 52.0          # where the sun has just gone down, behind the hills on the right

STARS = {
    True: [(3, 3, .8), (11, 1, .5), (18, 6, .45), (24, 2, .8), (33, 4, .5), (41, 1, .6), (47, 7, .45), (56, 3, .7),
           (61, 9, .45), (7, 11, .4), (29, 10, .3), (38, 12, .3), (14, 15, .3)],
    False: [(2, 2, .7), (7, 9, .5), (58, 4, .7), (62, 11, .45), (14, 1, .45), (27, 2, .4), (40, 1, .45),
            (50, 2, .4), (4, 15, .35)],
}


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(y))
    # the low glow where the sun went down: broad and soft, no disc, below the date
    for y in range(18, 34):
        for x in range(N):
            a = math.exp(-((x - SUN_X) / 20.0) ** 2) * smoothstep((y - 21.0) / 8.0) * 0.95
            if a > 0.01:
                put(im, x, y, ramp('yk_pink_sun', 4.2 + 0.8 * smoothstep((y - 26) / 6.0)), a)
    for x, y, a in STARS[art]:
        put(im, x, y, '#F2F0FF', a)


# ---- the far hills

def hill_top(x, art, layer):
    """The top row of a hill layer at column x. layer 0: the far range; 1: the nearer wooded hills."""
    if layer == 0:
        if art:
            h = (6.0 * math.exp(-((x - 14) / 11.0) ** 2) + 4.5 * math.exp(-((x - 40) / 9.0) ** 2)
                 + 3.0 * math.exp(-((x - 60) / 7.0) ** 2) + 1.2 * math.sin(x / 3.1))
            return 26.5 - h
        h = (8.0 * math.exp(-((x - 1) / 7.5) ** 2) + 7.0 * math.exp(-((x - 63) / 7.0) ** 2)
             + 0.8 * math.exp(-((x - 30) / 8.0) ** 2) + 0.4 * math.sin(x / 2.7))
        return 27.0 - h
    if art:
        h = 3.0 * math.exp(-((x - 5) / 8.0) ** 2) + 2.2 * math.exp(-((x - 49) / 8.0) ** 2) + 0.6 * math.sin(x / 2.3)
        return 29.0 - h
    h = 4.0 * math.exp(-((x - 3) / 6.0) ** 2) + 3.4 * math.exp(-((x - 60) / 6.0) ** 2) + 0.5 * math.sin(x / 2.3)
    return 29.2 - h


def hills(im, art):
    for layer in (0, 1):
        tops = [hill_top(x + 0.5, art, layer) for x in range(N)]
        for x in range(N):
            top = tops[x]
            slope = tops[min(N - 1, x + 1)] - tops[max(0, x - 1)]          # > 0: falls to the right, faces the sun
            for y in range(int(math.floor(top)), 33):
                a = max(0.0, min(1.0, y + 1 - top))
                if a <= 0:
                    continue
                depth = (y - top) / 6.0
                if layer == 0:
                    lit = smoothstep(slope * 0.9 + 0.3) * (0.6 + 0.4 * math.exp(-((x - SUN_X) / 20.0) ** 2))
                    st = 3.4 + 2.2 * lit - 0.8 * smoothstep(depth) + 0.5 * (vnoise(x, y * 2, 3, 71) - 0.5)
                    c = mix(ramp('yk_rivice_hill', st), sky_colour(y), 0.25)
                else:
                    lit = smoothstep(slope * 0.9 + 0.2) * 0.8
                    wood = smoothstep((vnoise(x * 1.3, y * 2.2, 2.5, 73) - 0.35) / 0.3)
                    st = 2.4 + 1.6 * lit - 1.6 * wood * smoothstep(depth * 2) + 0.3 * (noise(x, y, 75) - 0.5)
                    c = ramp('yk_rivice_hill', st)
                put(im, x, y, c, a)


# ---- the river's geometry

HV = 18.0             # the vanishing row: the river's far end, at the bend, is well short of it
FAR = 31.5            # the far shore's foot; the water begins on the next row
R = 0.75              # each unit of river upstream looks R times as deep as the one in front of it
LNR = math.log(1 / R)
CX = 40.0             # the column the river runs toward, round the bend
C0 = 1.74             # a pan's depth along the river, in units of w, per unit of its width across (spacing)


def row_of(w):
    return HV + 46.0 * R ** w


def aspect(y):
    """How flat a round pan looks at row y: flatter far off."""
    return 0.26 + 0.24 * smoothstep((y - 32.0) / 32.0)


def bank_x(y, side):
    """The water's edge at row y: side -1 the left bank (the high bank, close), 1 the right (a low far shore)."""
    u = max(0.0, y - FAR)
    if side < 0:
        return 23.0 - 2.6 * u - 0.05 * u * u + 0.7 * math.sin(u / 1.7)
    return 50.0 + 3.0 * u + 0.08 * u * u + 0.5 * math.sin(u / 1.4)


def brow_row(x):
    """The top of the high bank we stand on, in the panel's lower left corner: the row its snowy brow reaches at
    column x (below it is land)."""
    return 46.0 + 0.5 * x + 0.045 * x * x + 0.6 * math.sin(x / 1.9)


# ---- the water: dark near, rose far, streaked where it mirrors the glow

def water_colour(x, y):
    d = min(1.0, max(0.0, (y - FAR) / 32.0))
    st = 6.6 - 5.4 * d ** 0.55
    streak = smoothstep((vnoise(x * 0.2, y * 0.9, 2.0, 91) - 0.52) / 0.22)
    st += (1.6 - 0.3 * d) * streak
    glow = math.exp(-((x - SUN_X + 6 + (y - FAR) * 0.5) / 10.0) ** 2) * (1 - d) ** 1.2
    st += 1.3 * glow
    return ramp('yk_rivice_water', st)


_WATER = None


def water_image():
    global _WATER
    if _WATER is None:
        im = np.zeros((N, N, 3))
        for y in range(N):
            for x in range(N):
                im[y, x] = arr(water_colour(x + 0.5, y + 0.5))
        _WATER = im
    return _WATER.copy()


# ---- the pans: laid out once in a tile of river one unit of w long

PAIR = ((-0.42, 1.49, 0.19, 0.0), (0.05, 1.52, 0.16, 2.1))       # the two that nudge: a, w, size, turn
A_SPAN = 1.45         # the tile reaches this far either side of the river's middle (its far end is wide)


def _tile():
    rnd = random.Random(611)
    period = 1.0 / C0                  # the tile's length in the units pans are round in
    pans = [dict(a=a, v=w / C0 % period, rho=r, theta=t, seed=i + 1, tone=0.0, pair=i)
            for i, (a, w, r, t) in enumerate(PAIR)]

    def free(a, v, rho, gap):
        for p in pans:
            dv = (v - p['v']) % period
            dv = min(dv, period - dv)
            if math.hypot(a - p['a'], dv) < (rho + p['rho']) * gap + 0.015:
                return False
        return True

    for lo, hi, tries, gap in ((0.12, 0.23, 1500, 1.04), (0.06, 0.11, 1500, 1.05), (0.035, 0.05, 120, 1.3)):
        for _ in range(tries):
            rho = rnd.uniform(lo, hi)
            a = rnd.uniform(-A_SPAN, A_SPAN)
            v = rnd.uniform(0, period)
            # rafts of pans with open leads between them: a density that repeats with the tile
            ph = 2 * math.pi * v / period
            dens = 0.5 + 0.32 * math.cos(ph + 2.3 * a + 0.4) + 0.18 * math.cos(2 * ph - 3.1 * a + 1.3)
            if rnd.random() > dens ** 1.4:
                continue
            if free(a, v, rho, gap):
                pans.append(dict(a=a, v=v, rho=rho, theta=rnd.uniform(0, 6.283), seed=len(pans) + 1,
                                 tone=rnd.uniform(-1, 1), pair=None))
    for p in pans:
        p['w'] = p['v'] * C0
    pans[0]['w'], pans[1]['w'] = PAIR[0][1], PAIR[1][1]
    return pans


TILE = _tile()


def nudge(w):
    """The two pans' story by where they are (w of the pair): (how far the right one has come across to the left,
    the left one's extra turn, the slush heap's height 0..1)."""
    close = smoothstep((1.4 - w) / 0.2) * (1 - smoothstep((0.98 - w) / 0.24))
    turn = 0.9 * smoothstep((1.22 - w) / 0.3)
    heap = smoothstep((1.2 - w) / 0.07) * (1 - smoothstep((0.98 - w) / 0.12))
    return close, turn, heap


def pan_place(p, w):
    """A pan's centre (x, y) and radii (rx, ry) on the panel, and its turn, at w."""
    y = row_of(w)
    s = y - HV
    a = p['a']
    theta = p['theta'] + 1.4 * w
    if p['pair'] is not None:
        close, turn, _ = nudge(w)
        if p['pair'] == 1:
            a -= 0.11 * close
        else:
            a += 0.015 * close
            theta += turn
    rx = p['rho'] * s
    return CX + a * s, y, rx, rx * aspect(y), theta


def q2(v):
    return round(v * 2) / 2


def pan_cells(xc, yc, rx, ry, theta, seed):
    """The pixels of a pan, snapped to whole pixels: {(x, y): (radius 0..1, angle on the pan)}."""
    xq, yq, rxq, ryq = q2(xc), q2(yc), max(0.5, q2(rx)), max(0.5, q2(ry))
    out = {}
    for y in range(int(math.floor(yq - ryq - 1)), int(math.ceil(yq + ryq + 1)) + 1):
        for x in range(int(math.floor(xq - rxq - 1)), int(math.ceil(xq + rxq + 1)) + 1):
            u, v = (x + 0.5 - xq) / rxq, (y + 0.5 - yq) / ryq
            phi = math.atan2(v, u)
            irr = (1 + 0.07 * math.sin(2 * (phi - theta) + seed) + 0.06 * math.sin(3 * (phi - theta) + 2 * seed)
                   + 0.03 * math.sin(5 * (phi - theta) + 3 * seed))
            r = math.hypot(u, v) / irr
            if r <= 1.0:
                out[(x, y)] = (r, phi)
    if ryq > 1.0 and out:
        # no lone bumps: drop a top or bottom row only one or two pixels long, then any pixel with fewer than two
        # neighbours in the pan
        rows = {}
        for (x, y) in out:
            rows.setdefault(y, []).append(x)
        for y in (min(rows), max(rows)):
            if len(rows[y]) <= 2 and len(rows) > 2:
                out = {q: v for q, v in out.items() if q[1] != y}
        out = {(x, y): v for (x, y), v in out.items()
               if sum((x + dx, y + dy) in out for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) >= 2}
    if ryq <= 1.0 and out:
        # a far or small pan is a flat dash: keep its widest row only, so it never makes a plus
        rows = {}
        for (x, y) in out:
            rows.setdefault(y, []).append(x)
        keep = max(rows, key=lambda y: (len(rows[y]), -abs(y + 0.5 - yq)))
        out = {q: v for q, v in out.items() if q[1] == keep}
    return out, (xq, yq, rxq, ryq)


def haze_of(y):
    return 0.45 * (1 - smoothstep((y - FAR - 1.0) / 10.0)) ** 1.3


def pan_paint(im, cells, geom, theta, seed, tone, fade=1.0):
    """Paint a pan: a lilac top with soft slush, a rim of uneven lumps (pink-white on the far side, where the last
    light catches it), a blue side face toward us and a blue shadow on the water. Each row's two end pixels are half
    water, so a pan that moves a pixel changes no pixel by much."""
    xq, yq, rxq, ryq = geom
    if not cells:
        return
    rows = {}
    for (x, y) in cells:
        rows.setdefault(y, []).append(x)
    big = ryq >= 1.5
    side = 0 if ryq < 1.0 else (2 if ryq >= 3.5 else 1)
    paint = {}
    for (x, y), (r, phi) in cells.items():
        v = (y + 0.5 - yq) / ryq
        edge = any((x + dx, y + dy) not in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        lump = 0.5 + 0.5 * math.cos(4 * (phi - theta) + seed) * math.cos(2 * (phi - theta) + 0.5 * seed)
        if edge or not big:
            if v < 0.15:
                st = 7.0 + 1.0 * lump + 0.2 * tone
            else:
                st = 5.9 + 0.8 * lump + 0.2 * tone
        else:
            lx = (x - xq) * math.cos(theta) + (y - yq) * 2 * math.sin(theta)
            ly = -(x - xq) * math.sin(theta) + (y - yq) * 2 * math.cos(theta)
            st = 5.9 + 0.25 * tone - 0.3 * v + 0.5 * (vnoise(lx + 40, ly + 40, 2.6, seed) - 0.5)
        paint[(x, y)] = ramp('yk_rivice_pan', st)
    for y, xs in rows.items():
        if len(xs) >= 2:
            for x in (min(xs), max(xs)):
                paint[(x, y)] = mix(paint[(x, y)], hexc(im[y, x]) if 0 <= x < N and 0 <= y < N else paint[(x, y)], 0.5)
    if big:
        # each column's far end pixel is half water too, so a pan moving down a row changes no pixel by much
        tops = {}
        for (x, y) in cells:
            tops[x] = min(tops.get(x, 99), y)
        for x, y in tops.items():
            if 0 <= x < N and 0 <= y < N and len(rows[y]) > 2 and x not in (min(rows[y]), max(rows[y])):
                paint[(x, y)] = mix(paint[(x, y)], hexc(im[y, x]), 0.45)
    # the side face and the shadow under the near edge
    cols = {}
    for (x, y) in cells:
        cols[x] = max(cols.get(x, -99), y)
    low = {}
    for x, yb in cols.items():
        for t in range(1, side + 1):
            low[(x, yb + t)] = ramp('yk_rivice_pan', 2.7 if t == 1 else 2.1)
        if side:
            q = (x, yb + side + 1)
            if 0 <= q[0] < N and 0 <= q[1] < N:
                low[q] = mix(hexc(im[q[1], q[0]]), '#060A26', 0.45)
    lrows = {}
    for (x, y) in low:
        lrows.setdefault(y, []).append(x)
    for (x, y), c in low.items():
        xs = lrows[y]
        if (x == min(xs) or x == max(xs)) and 0 <= x < N and 0 <= y < N:
            low[(x, y)] = mix(c, hexc(im[y, x]), 0.5)
    hz = haze_of(yq)
    for q, c in list(low.items()) + list(paint.items()):
        x, y = q
        if 0 <= x < N and 0 <= y < N:
            if hz > 0.01:
                c = mix(c, water_colour(x + 0.5, y + 0.5), hz)
            put(im, x, y, c, fade)


def slush_heap(im, x0, y0, h):
    """A ridge of broken slush pushed up where two pans grind, h 0..1."""
    if h <= 0.05:
        return
    pts = [(0, 0, 0.0), (-1, 0, 0.1), (1, 0, 0.15), (0, -1, 0.25), (-1, -1, 0.4), (1, -1, 0.45), (0, -2, 0.6),
           (-2, 0, 0.5), (2, 0, 0.55), (0, 1, 0.3), (-1, -2, 0.8), (2, -1, 0.85)]
    for dx, dy, need in pts:
        if h > need:
            a = min(1.0, (h - need) / 0.25)
            st = {-2: 8.6, -1: 7.4, 0: 4.2, 1: 2.8}[dy] - 0.5 * (dx > 0)
            put(im, x0 + dx, y0 + dy, ramp('yk_rivice_pan', st), a)


def ice_state(j):
    """The river at ice state j (0..STATES-1): water and pans, far to near."""
    t = j / STATES
    im = water_image()
    items = []
    for m in range(-1, 9):
        for p in TILE:
            w = p['w'] + m - t
            y = row_of(w)
            if y < FAR + 0.6 or y > N + 8:
                continue
            items.append((w, p))
    items.sort(key=lambda it: -it[0])
    heap = None
    for w, p in items:
        x, y, rx, ry, theta = pan_place(p, w)
        cells, geom = pan_cells(x, y, rx, ry, theta, p['seed'])
        fade = smoothstep((y - FAR - 0.6) / 3.0)
        pan_paint(im, cells, geom, theta, p['seed'], p['tone'], fade)
        if p['pair'] == 1:
            _, _, h = nudge(w)
            mid = [q for q in cells if q[1] == int(geom[1])]
            if mid and h > 0.05:
                heap = (min(mid)[0], int(geom[1] - geom[3]) + 1, h)
    if heap:
        slush_heap(im, *heap)
    return im


# ---- the land: banks, shore ice, spruce

def far_spruce(im, cx, foot, height, width, seed, tone=0.0, haze=0.0):
    """A narrow spruce in the distance, hazed toward the twilight by `haze` (0..1)."""
    for y in range(int(foot - height), int(foot) + 1):
        t = (y - (foot - height)) / height
        w = width * (0.1 + 0.9 * t) * (0.85 + 0.3 * noise(y, seed, 51))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if a <= 0:
                continue
            s = 2.0 + tone + 0.8 * (noise(x, y, seed) - 0.5) - 0.6 * t
            c = ramp('yk_spruce', s)
            if x + 0.5 > cx - w * 0.1 and noise(x, y, seed + 3) > 0.5 and y % 2 == seed % 2:
                c = mix(c, ramp('yk_snow', 4.4), 0.5)
            put(im, x, y, mix(c, ramp('yk_rivice_hill', 3.2), haze), a)


def spire_spruce(im, cx, foot, height, width, seed, lit_side=1):
    """A near black spruce close by: a narrow spire whose boughs hang in uneven clumps, a little club at the top,
    lumps of snow on the bough tops (pink-white on the side toward the glow) and a faint rose rim on that side."""
    top = foot - height
    widths = {}
    for y in range(int(top), int(foot) + 1):
        t = (y - top) / height
        club = 0.9 * math.exp(-((y - top - 2.5) / 1.6) ** 2)
        base = width * (0.08 + 0.92 * t ** 0.9)
        wl = base * (0.45 + 0.8 * (vnoise(0, y, 2.3, seed) * 0.7 + 0.3 * noise(y, seed, 62))) + club
        wr = base * (0.45 + 0.8 * vnoise(1, y, 2.1, seed + 9)) + club
        widths[y] = (wl, wr)
    for y, (wl, wr) in widths.items():
        for x in range(int(cx - wl - 1), int(cx + wr + 2)):
            dx = x + 0.5 - cx
            w = wl if dx < 0 else wr
            a = max(0.0, min(1.0, w + 0.5 - abs(dx)))
            if a <= 0:
                continue
            s = 1.8 + 0.8 * (noise(x, y, seed) - 0.5) - 0.6 * (y - top) / height
            put(im, x, y, ramp('yk_spruce', s), a)
            if abs(dx) > w - 1.0 and dx * lit_side > 0:
                put(im, x, y, ramp('yk_pink_sun', 1.4), 0.4 * a)
        above = widths.get(y - 1, (0, 0))
        for x in range(int(cx - wl), int(cx + wr) + 1):                      # snow where a bough juts out
            dx = x + 0.5 - cx
            if abs(dx) > (above[0] if dx < 0 else above[1]) + 0.6 and abs(dx) < (wl if dx < 0 else wr) - 0.2:
                if noise(x, y, seed + 5) > 0.3:
                    lit = dx * lit_side > 0
                    put(im, x, y, warm_snow(0.3) if lit else ramp('yk_snow', 4.4), 0.85)


def treeline(im, art):
    """The far shore's spruce along the bend: rounded stands of narrow trees, their feet one dark band."""
    rnd = random.Random(420)
    x = -1.0
    trees = []
    while x < 65:
        clump = vnoise(x, 0, 6, 421)
        side = max(smoothstep((12 - x) / 12.0), smoothstep((x - 52) / 12.0))
        h = 1.6 + 2.6 * clump + 3.0 * side + rnd.uniform(0, 1.2)
        foot = FAR + rnd.uniform(-0.4, 0.4)
        top = foot - h
        if not art and 10 <= x <= 54:
            top = max(top, 26.2)
        trees.append((x, foot, foot - top, rnd.randint(0, 999)))
        x += rnd.uniform(1.0, 2.2)
    for x, f, h, sd in sorted(trees, key=lambda t: -t[2]):
        far_spruce(im, x, f, h, 0.8 + 0.16 * h, sd, tone=rnd.uniform(-0.3, 0.3), haze=0.42)
    for x in range(N):                     # the far shore's snow, a pale line at the water
        put(im, x, 31, mix(ramp('yk_spruce', 1.4), ramp('yk_rivice_hill', 3.0), 0.35), 0.8)


def banks(im, art):
    """The banks either side of the river: spruce forest down to a narrow snowy shore, and shore ice along the
    water. Returns the land's cover (1 where land hides the water)."""
    cover = np.zeros((N, N))
    rnd = random.Random(77)
    for y in range(31, N):
        depth = max(0.0, (y - FAR) / 32.0)
        for side in (-1, 1):
            edge = bank_x(y + 0.5, side)
            shelf = 0.8 + 2.2 * depth
            shore = 1.5 + 9.0 * depth ** 1.2
            for x in range(N):
                d = (x + 0.5 - edge) * side            # > 0 on the land
                if d <= -shelf - 1:
                    continue
                if d > shore:
                    # the forest floor, deep in blue shade between the trees
                    c = mix(ramp('yk_snow', 1.3 + 0.5 * vnoise(x, y, 6, 37)), ramp('yk_rivice_hill', 3.2),
                            0.4 * (1 - smoothstep(depth * 3.2)))
                    a = 1.0
                elif d > 0:
                    # the snowy shore: rose on the high bank facing the glow, lilac on the far shore
                    a = min(1.0, d + 0.5)
                    up = d / shore
                    if side < 0:
                        c = mix(ramp('yk_snow', 5.2), warm_snow(0.4 + 0.2 * vnoise(x, y, 6, 31)), smoothstep(up * 1.4))
                    else:
                        c = ramp('yk_snow', 4.6 + 0.3 * up)
                else:
                    # shore ice: a flat shelf, its water edge a thin blue face
                    a = min(1.0, d + shelf + 0.5)
                    c = ramp('yk_rivice_pan', 6.0 + 0.3 * vnoise(x, y, 5, 35) if d > -shelf + 1 else 3.0)
                put(im, x, y, c, a)
                cover[y, x] = max(cover[y, x], a)
    # the forest: rows of spires, far ones first, standing back from the shore, taller toward us
    trees = []
    for side in (-1, 1):
        foot = 32.0
        while foot < N + 6:
            scale = (foot - HV) / 46.0
            edge = bank_x(foot, side) - side * (1.5 + 9.0 * (max(0.0, foot - FAR) / 32.0) ** 1.2)
            step = 1.0 + 2.2 * scale
            x = edge
            while (x > -6) if side < 0 else (x < N + 6):
                h = (2.0 + 13.0 * (scale - 0.3)) * (0.7 + 0.6 * vnoise(x, foot, 5, 39)) + rnd.uniform(0, 1.2)
                trees.append((foot + rnd.uniform(-0.4, 0.4), x + rnd.uniform(-0.4, 0.4), h, rnd.randint(0, 999)))
                x += side * step * rnd.uniform(0.8, 1.3)
            foot += 0.8 + 1.6 * scale
    for foot, x, h, sd in sorted(trees):
        top = foot - h
        if not art and 10 <= x <= 54:
            top = max(top, 26.3)
        if foot - top >= 1.5:
            far_spruce(im, x, foot, foot - top, 0.55 + 0.15 * (foot - top), sd, tone=0.3 * (noise(sd, 1, 2) - 0.5),
                       haze=0.4 * (1 - smoothstep((foot - FAR) / 10.0)))
    # the tall spruce close by, framing the river: on the high bank to the left, the far shore to the right
    # the high bank we stand on: a snowy brow in the lower left corner, rose where the glow reaches it, its drop
    # to the water in blue shade
    for x in range(N):
        b = brow_row(x + 0.5)
        for y in range(int(math.floor(b)), N):
            a = max(0.0, min(1.0, y + 1 - b))
            if a <= 0:
                continue
            down = y - b
            c = mix(warm_snow(0.4 + 0.1 * vnoise(x, y, 5, 41)), ramp('yk_snow', 4.6), smoothstep(down / 7.0))
            if down < 1.0:
                c = mix(ramp('yk_snow', 6.4), c, 0.3)
            put(im, x, y, c, a)
            cover[y, x] = max(cover[y, x], a)
    # the tall spruce close by, framing the river: on the high bank to the left, the far shore to the right
    spire_spruce(im, 3.5, 60, 52, 4.8, 7, lit_side=1)
    spire_spruce(im, 10.5, 60, 22, 3.0, 3, lit_side=1)
    spire_spruce(im, 61.0, 37, 29, 3.6, 11, lit_side=-1)
    return cover


_LAND = {}


def land(art):
    """Everything still: sky, hills, the far treeline, banks and spruce; and where it covers the water."""
    if art not in _LAND:
        im = np.zeros((N, N, 3))
        sky(im, art)
        hills(im, art)
        treeline(im, art)
        cover = banks(im, art)
        # all of the land above the water's first row
        for y in range(0, 32):
            cover[y, :] = 1.0
        # the spruce, wherever they reach down over the water
        _LAND[art] = (im, cover)
    return _LAND[art]


# ---- frost smoke

def _smoke_sources():
    """Where frost smoke rises: points of open water in the tile, clear of every pan and apart from each other, a
    few of them tall: (a, w, height, seed)."""
    rnd = random.Random(808)
    out = []
    for _ in range(6000):
        a, w = rnd.uniform(-0.95, 0.75), rnd.uniform(0, 1)
        gap = min(math.hypot(a - p['a'], min(abs(w - p['w']), 1 - abs(w - p['w'])) / C0) - p['rho'] for p in TILE)
        if gap < 0.025:
            continue
        if all(math.hypot(a - b, min(abs(w - v), 1 - abs(w - v)) / C0) > 0.14 for b, v, _, _ in out):
            out.append((a, w, rnd.choice((0.5, 0.6, 0.7, 1.0, 1.3)), len(out)))
        if len(out) == 11:
            break
    return out


SMOKE = _smoke_sources()


def smoke(im, p, art):
    """Frost smoke: thin wisps rising from the open water, densest at the water, leaning downwind and thinning out
    as they climb, their texture rising through them twice a loop; and a low haze of it over the far reach."""
    t = p / BEATS
    layer = np.zeros((N, N))
    for m in range(-1, 6):
        for a, w0, tall, i in SMOKE:
            w = w0 + m - t
            yb = row_of(w)
            if yb < FAR + 1.0 or yb > N + 12:
                continue
            s = (yb - HV) / 46.0
            xb = CX + a * (yb - HV)
            hgt = (3 + 15 * s) * tall
            for y in range(int(yb - hgt) - 1, int(yb) + 1):
                u = (yb - (y + 0.5)) / hgt                      # 0 at the water, 1 at the top
                if u < -0.05 or u > 1.0:
                    continue
                uu = max(0.0, u)
                mid = xb + 0.8 * hgt * uu ** 1.3 + 0.6 * s * math.sin(2 * math.pi * (uu * 1.1 + 0.29 * i))
                wid = (0.5 + 1.1 * s) * (0.8 + 1.2 * uu)
                wave = 0.6 + 0.4 * math.cos(2 * math.pi * ((y + 0.5 - yb) / (2.5 + 3 * s) + 2 * t + 0.37 * i))
                dens = smoothstep((u + 0.05) / 0.25) * (1 - uu) ** 1.2 * wave
                for x in range(int(mid - wid - 2), int(mid + wid + 3)):
                    d = abs(x + 0.5 - mid) / max(0.5, wid)
                    al = math.exp(-2.0 * d * d) * dens * 0.75
                    if 0 <= x < N and 0 <= y < N and al > 0.03 and face_ok(x, y, art):
                        layer[y, x] = 1 - (1 - layer[y, x]) * (1 - al)
    # a low haze of frost smoke over the far reach of the river
    for y in range(29, 38):
        for x in range(N):
            al = 0.3 * math.exp(-((y - 32.5) / 2.0) ** 2) * (0.6 + 0.4 * math.cos(2 * math.pi * (x / 21.0 - t)))
            if face_ok(x, y, art):
                layer[y, x] = 1 - (1 - layer[y, x]) * (1 - al)
    ys, xs = np.nonzero(layer > 0.02)
    for y, x in zip(ys, xs):
        a = round(layer[y, x] * 10) / 10
        c = mix(ramp('yk_smoke', 8.4), ramp('yk_pink_sun', 8.0), 0.25 * smoothstep((x - 26) / 30.0))
        put(im, x, y, c, a)


# ---- ravens: hand-drawn sprites facing right, mirrored to face left, never rotated

RAVEN = {
    'up': ['K......K.',
           '.K....KK.',
           '.KK..KK..',
           '..KKKKKBB',
           '..KKK....'],
    'down': ['.........',
             'KK.....KK',
             '.KKK.KKK.',
             '..KKKKKBB',
             '..KK.....'],
    'call': ['..........',
             'KK.....KK.',
             '.KKK.KKK.B',
             '..KKKKKKB.',
             '..KK....B.'],
}
RAVEN_COL = {'K': '#0A0A18', 'B': '#1C1C2A'}

# Each raven: its first pose, a lift in rows, and the poses it calls in (beak open).
RAVENS = ((1, 0, (6, 7, 10, 11)), (8, 4, ()), (15, -3, ()))
SPAN = 15                                  # poses a raven is in sight


def raven_path(q, art):
    """(x, y) of a raven's sprite top-left at q (0 entering .. 1 leaving)."""
    if art:
        # down from above between the tall spruce, low over the hills, and up and away
        pts = [(13, -6), (20, 9), (31, 16), (42, 14), (50, 4), (55, -7)]
    else:
        # in low past the dark foot of the left spruce, across the far river below row 28, out on the right
        pts = [(-11, 33), (8, 35), (30, 36), (48, 34), (60, 31), (72, 29)]
    seg = q * (len(pts) - 1)
    i = min(len(pts) - 2, int(seg))
    u = seg - i
    (ax, ay), (bx, by) = pts[i], pts[i + 1]
    return ax + (bx - ax) * u, ay + (by - ay) * u


def ravens(im, p, art):
    for k, (start, lift, calls) in enumerate(RAVENS):
        q = (p - start) / SPAN
        if not 0 <= q <= 1:
            continue
        x, y = raven_path(q, art)
        x, y = int(round(x)), int(round(y + lift))
        if not art:
            # keep clear of the clock's still space: below row 28 between the side columns
            while any(10 <= x + i <= 54 for i in range(-1, 10)) and y < 29:
                y += 1
        pose = 'call' if p in calls else ('up' if (p - start) % 4 < 2 else 'down')
        rows = RAVEN[pose]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in RAVEN_COL and face_ok(x + i, y + j, art):
                    put(im, x + i, y + j, RAVEN_COL[ch])


# ---- frames

_STATES = {}


def river_state(j, art):
    key = (j % STATES, art)
    if key not in _STATES:
        im = ice_state(j % STATES)
        lim, cover = land(art)
        _STATES[key] = im * (1 - cover[..., None]) + lim * cover[..., None]
    return _STATES[key]


def frame_at(p, art):
    if p % 2:
        im = river_state((p + 1) // 2, art).copy()
    else:
        im = 0.5 * river_state(p // 2, art) + 0.5 * river_state(p // 2 + 1, art)
    smoke(im, p, art)
    ravens(im, p, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        # one frame on, so that frame 0 is a crisp pose held for two frames, not the beat's blend
        _CACHE[art] = np.stack([poses[beat((k + 1) % FRAMES)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'river')


if __name__ == '__main__':
    keep = {sky_colour(y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops()}, keep=keep)
    pk.finish(problems, code)
