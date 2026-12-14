"""saguenay-ice-fishing: Fishing Village on the Fjord, a design of the Québec series.

The picture. Dusk in deep winter on the frozen Saguenay fjord. The fjord runs away from us between high, steep, dark
walls of rock, headland behind headland, each one lower and hazier toward the far end, where the sky glows pink and
gold over low violet hills. The walls are big crag masses in navy and violet, their upper faces lit mauve-rose by the
sky, with short thick snow on a few ledges and spruce along their tops. On the flat white ice between them stands a
little village of ice-fishing huts: small wooden cabins, each painted its own cheerful colour (red, yellow,
turquoise, lime, orange, blue), with snow on their roofs, a stovepipe on each and one warm window, scattered along
packed-snow streets that run away toward the fjord's far end, smaller and closer together as they go. A few lamp posts
glow along the streets, and a small snowmobile stands parked by a hut. The ice is cream and pink where the sky lights
it, lilac and blue in the huts' shadows and the ruts.

Something alive. A small dark dog (8 px long) trots along the front street; one tiny person in a modern coat and toque
steps out of a hut's door. Smoke rises from every chimney.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so nothing can flip there and back inside 0.6 s. Frame 0: the village at rest, smoke
rising, the dog standing by the red hut's door. The dog turns and trots along the front street to the turquoise hut,
stops at its door and sniffs; the door opens with a warm glow and a tiny figure steps out onto the snow, the dog wags,
turns and trots home; the figure steps back in and the door closes, its glow fading through rose to the dark wood. All
the while the smoke columns rise and swell, the lamps burn steady and a few flakes drift down. The dog is a set of
fixed hand-drawn sprites (standing, two trotting poses, sniffing, mirrored for the way home), never rotated; it moves
one pixel on each of the beat's two changing frames and holds on the third.

How it is drawn. The still picture is painted once per version as colours over a float image: the sky in steps of
qc_dusk, the far hills, the fjord's walls (polygons with smooth edges, broken into hand-placed crags of set tones in
qc_saguenay_crag and qc_saguenay_rock, hazed toward the dusk the further they stand), the ice in qc_snow with a gold
sheen down the middle from qc_river, the streets and their banks, then the huts back to front, each a box in
perspective from crisp whole pixels: a front, a shaded side receding toward the fjord's far end, a snowy roof with a
dark eave, a stovepipe, one window. Each pose then lays the smoke, the door's glow, the figures and the flakes over it.

The face. The clock and the date sit on the still deep-blue sky in the series' cream and peach. The near walls rise in
the side columns; between them the headlands stay below row 26, and all that moves between x 10 and 54 stays below row
28 (smoke from the middle huts thins away before it). The art version raises the middle headlands high into the sky,
lets the smoke climb, and adds a few lit clouds and faint stars.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'saguenay-ice-fishing'
FRAMES, SPEED = 48, 200
META = {"title": "Fishing Village on the Fjord", "category": "creative",
        "description": "A village of brightly painted ice-fishing huts on the frozen Saguenay fjord at dusk, chimneys "
                       "smoking between steep dark cliffs, a dog trotting down the snowy street. #quebec #winter "
                       "#pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light (from dufferin_slide.py): blue-white snow, pink-gold dusk, warm window light

pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    'qc_river': pk.make_ramp(['#2A2C78', '#54469A', '#9A64AA', '#E08CA4', '#FFB894', '#FFDCA8']),
    # this design's own: the fjord's rock walls, navy to a dusty violet
    'qc_saguenay_rock': pk.make_ramp(['#0A0A2E', '#141444', '#20205A', '#30306C', '#46407E', '#625690', '#8A76A4']),
    # the crags' upper faces, lit by the dusk sky: violet through mauve to a warm rose
    'qc_saguenay_crag': pk.make_ramp(['#1E1A50', '#362A66', '#563A7A', '#7E4E86', '#A8668E', '#D08A9A']),
    # spruce on the cliff tops
    'qc_saguenay_fir': pk.make_ramp(['#08142A', '#0E2036', '#162E44', '#204452', '#346064']),
    # the huts' paint, each from its violet dusk shade to its lit colour
    'qc_saguenay_red': pk.make_ramp(['#2A1040', '#6A1C44', '#B02C40', '#E4504A', '#FF8A74', '#FFC8B0']),
    'qc_saguenay_yellow': pk.make_ramp(['#3A2044', '#86502E', '#D49A2C', '#F8C83C', '#FFE47C', '#FFF6C8']),
    'qc_saguenay_turq': pk.make_ramp(['#0E2050', '#10486A', '#188A92', '#30BEB4', '#84E4D0', '#D8FAEC']),
    'qc_saguenay_lime': pk.make_ramp(['#142846', '#2C5640', '#62962E', '#9CCC3C', '#D2EE7C', '#F4FCC8']),
    'qc_saguenay_orange': pk.make_ramp(['#301440', '#7A2E38', '#D0602C', '#F88E3C', '#FFC078', '#FFE6C0']),
    'qc_saguenay_blue': pk.make_ramp(['#141C5A', '#1C3890', '#2C60C6', '#5A90E6', '#A0C8F8', '#E0F0FF']),
    # wind-swept bare ice: deep blue to a pale glassy sheen
    'qc_saguenay_ice': pk.make_ramp(['#1E3488', '#3A62B4', '#78A2DA', '#B8D4F0', '#EAF4FF']),
    # dark wood, stovepipes, door frames and posts
    'qc_saguenay_wood': pk.make_ramp(['#0E0A22', '#1C1432', '#302444', '#4A3A58', '#6C5A72', '#9A8898']),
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


POSES = beat(FRAMES - 1) + 1          # 32 poses a loop

# ---- polygons with smooth edges

SS = 4
_G = (np.arange(N * SS) + 0.5) / SS


def cover(pts):
    """How much of each pixel the polygon pts [(x, y)] covers (pixel (x, y) spans x..x+1, y..y+1), as an N x N array."""
    px, py = np.meshgrid(_G, _G)
    inside = np.zeros(px.shape, bool)
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        if y0 == y1:
            continue
        cross = ((y0 <= py) & (py < y1)) | ((y1 <= py) & (py < y0))
        xi = x0 + (py - y0) * (x1 - x0) / (y1 - y0)
        inside ^= cross & (px < xi)
    return inside.reshape(N, SS, N, SS).mean(axis=(1, 3))


# ---- layout

H = 31                 # the horizon: the fjord's far end; the ice starts on the next row
VPX = 34.0             # the column the fjord runs away to


def depth(y):
    """0 at the horizon .. 1 at the panel's foot: how near a row of the ice is."""
    return max(0.0, min(1.0, (y - H) / (N - 1 - H)))


def shore(side, y):
    """The column where the ice meets the foot of the wall at row y (side -1 left, +1 right)."""
    d = depth(y)
    return VPX + side * (2.5 + 36.0 * d ** 1.05)


# ---- the sky

def sky_stops(art):
    d = [ramp('qc_dusk', s) for s in range(11)]
    if art:
        return [(0, d[0]), (8, d[1]), (14, d[2]), (19, d[3]), (23, d[4]), (26, d[5]), (28, d[7]), (30, d[9]),
                (31, d[10]), (63, d[10])]
    return [(0, d[0]), (10, d[1]), (18, d[2]), (25, d[3]), (27, d[5]), (29, d[7]), (31, d[9]), (32, d[10]),
            (63, d[10])]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    if art:
        for cx, cy, w in ((33, 9, 7), (40, 16, 5)):
            for y in range(cy - 1, cy + 2):
                for x in range(int(cx - w), int(cx + w) + 1):
                    u = ((x - cx) / w) ** 2 + ((y - cy + 0.3) / 1.4) ** 2 + 0.6 * (vnoise(x, y * 3, 3, 8) - 0.5)
                    if u < 1:
                        put(im, x, y, ramp('qc_dusk', 6.4 if y > cy - 1 else 4.4), 0.7)
        for x, y in ((27, 3), (44, 6), (21, 7), (37, 2), (48, 11)):
            put(im, x, y, '#8C90D8', 0.6)


def far_hills(im):
    """Low hills at the fjord's far end, rose-violet in the haze, just above the horizon."""
    for x in range(N):
        top = H - 0.2 - 1.2 * vnoise(x, 0, 6.0, 3) - 0.5 * smoothstep((x - 30) / 8)
        for y in range(int(top), H + 2):
            a = min(1.0, y + 1 - top)
            put(im, x, y, mix(ramp('qc_dusk', 4.6), ramp('qc_snow', 4.8), 0.35 + 0.15 * (y - top)), a)


# ---- the fjord's walls

def headlands(art):
    """The walls' headlands, far to near: (polygon, haze 0 near .. 1 far, side, seed). Each juts out from its wall, its
    top a rounded ridge, its face falling steeply to the ice at the shore."""
    def hl(side, x_out, top, x_in, foot_y, hump, seed, haze):
        # x_out: where it leaves the panel or meets the headland in front; x_in: its inner (fjord-side) top corner;
        # foot_y: the row where its face meets the shore
        pts = []
        steps = 10
        for i in range(steps + 1):
            u = i / steps
            x = x_out + (x_in - x_out) * u
            y = top + hump * (u ** 2.2) - 0.8 * math.sin(math.pi * u) + 0.9 * (vnoise(x, 0, 3.0, seed) - 0.5)
            pts.append((x, y))
        fx = shore(side, foot_y)
        # the face: steep, bulging a little, then the talus into the ice
        pts.append((x_in + side * 0.8, top + hump + 3.0 + 0.3 * (foot_y - top - hump)))
        pts.append((fx - side * 1.0, foot_y - 1.5))
        pts.append((fx + side * 1.5, foot_y + 0.5))
        far = x_out - side * 6
        pts.append((far, foot_y + 0.5 + abs(fx - far) * 0.9))
        return (pts, haze, side, seed)

    if art:
        return [
            hl(-1, 22.0, 27.0, 31.5, 32.5, 3.0, 11, 0.9),
            hl(+1, 46.0, 25.5, 36.5, 32.5, 4.5, 12, 0.85),
            hl(-1, 12.0, 19.0, 27.5, 35.0, 6.0, 13, 0.6),
            hl(+1, 54.0, 17.0, 40.5, 36.0, 7.0, 14, 0.55),
            hl(-1, -2.0, 8.0, 23.0, 40.0, 7.0, 15, 0.3),
            hl(+1, 66.0, 5.0, 45.5, 41.0, 9.0, 16, 0.28),
            hl(-1, -6.0, -2.0, 11.0, 50.0, 6.0, 17, 0.0),
            hl(+1, 70.0, -3.0, 54.0, 49.0, 7.0, 18, 0.0),
        ]
    return [
        hl(-1, 22.0, 29.4, 31.5, 32.5, 1.0, 11, 0.9),
        hl(+1, 46.0, 29.2, 36.5, 32.5, 1.2, 12, 0.85),
        hl(-1, 10.0, 26.0, 27.5, 35.0, 2.4, 13, 0.42),
        hl(+1, 55.0, 26.0, 40.5, 36.0, 2.6, 14, 0.4),
        hl(-1, -6.0, 2.0, 10.0, 49.0, 4.0, 17, 0.0),
        hl(+1, 70.0, 3.0, 54.0, 48.0, 5.0, 18, 0.0),
    ]


def crag_cells(seed, side, haze, pts):
    """Crag centres for a headland: big masses on a jittered grid, coarse on the near walls, finer further off."""
    rnd = random.Random(seed)
    sx, sy = (8.0, 10.0) if haze < 0.2 else (6.0, 7.0) if haze < 0.5 else (4.0, 4.0)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    out = []
    y = min(ys) + sy * 0.4
    row = 0
    while y < max(ys) + sy:
        x = min(xs) - sx + (row % 2) * sx / 2
        while x < max(xs) + sx:
            out.append((x + rnd.uniform(-1.5, 1.5), y + rnd.uniform(-1.5, 1.5), rnd.uniform(2.2, 3.6), rnd.random()))
            x += sx
        y += sy
        row += 1
    return out


def wall(im, spec):
    """A headland: each pixel belongs to the nearest crag (in cells warped by noise, leaning in toward the fjord). A
    crag is a mass: its sky-side half lit mauve-rose, strongest along its upper face and fading down, its fjord-side
    half in violet shade, darkest at its edge, a dark crack under its foot. Snow lies thick on a few ledges and on the
    top, with spruce along it; the further headlands are hazed toward the far end's light."""
    pts, haze, side, seed = spec
    cov = cover(pts)
    cells = crag_cells(seed, side, haze, pts)
    ys, xs = np.nonzero(cov > 0.02)
    ident = {}
    for y, x in zip(ys, xs):
        wx = 2.4 * (vnoise(x, y, 4.0, seed + 20) - 0.5)
        wy = 2.0 * (vnoise(x, y, 4.0, seed + 30) - 0.5)
        best, bi = 1e9, 0
        for i, (cx, cy, _, _) in enumerate(cells):
            dx, dy = x + wx - cx, y + wy - cy
            dx -= side * 0.3 * dy
            d = dx * dx + (dy / 1.8) ** 2
            if d < best:
                best, bi = d, i
        ident[(x, y)] = bi
    tops = {}
    for y, x in zip(ys, xs):
        if cov[y, x] > 0.3 and (x not in tops or y < tops[x]):
            tops[x] = y
    gorge = -side                                    # the way toward the fjord's middle
    hz = mix(ramp('qc_dusk', 3.6), ramp('qc_snow', 4.0), 0.45)
    for y, x in zip(ys, xs):
        i = ident[(x, y)]
        cx, cy, body, r = cells[i]
        dt = 0
        while dt < 10 and ident.get((x, y - dt - 1)) == i:
            dt += 1
        sd = (x - cx - 0.3 * gorge * (y - cy)) * gorge + 1.6 * (vnoise(x * 0.7, y * 0.3, 2.0, seed + 22) - 0.5)
        fade = 1 - smoothstep(dt / 11)
        if haze >= 0.5:
            # far: one soft mass, gullies running down, a lit rim
            g = vnoise(x * 0.9, y * 0.25, 1.6, seed + 5)
            c = ramp('qc_saguenay_rock', 3.2 + 1.6 * g - 0.8 * (x - VPX) * side / 20)
        elif sd < -0.5:
            c = ramp('qc_saguenay_crag', 2.4 + 2.6 * fade + 0.3 * (body - 2.8))
        elif sd < 2.5:
            c = ramp('qc_saguenay_rock', body + 0.2 * vnoise(x, y, 2.0, seed + 24))
        else:
            c = ramp('qc_saguenay_rock', body - 1.3)
        if haze < 0.5 and ident.get((x, y + 1), i) != i and dt > 1 and sd > -0.5 and vnoise(x, y, 3.0, seed + 27) > 0.5:
            c = ramp('qc_saguenay_rock', 0.6)
        t = tops.get(x, y)
        if y - t < (1.5 if haze < 0.5 else 1):        # the snowy top, rose on its lip
            c = ramp('qc_snow', 6.8 + 1.0 * vnoise(x, 0, 2.0, seed + 4) - 1.0 * (y - t))
        c = mix(c, hz, 0.7 * haze)
        put(im, x, y, c, cov[y, x])
    # snow on a few ledges of the near walls: short thick patches lying on a crag's upper face, near its middle
    if haze < 0.2:
        for i, (cx, cy, body, r) in enumerate(cells):
            if r > 0.17:
                continue
            w = 4 + int(r * 14)
            for x in range(int(cx - w / 2 - gorge * 1), int(cx + w / 2 - gorge * 1) + 1):
                col = [y for (xx, y), j in ident.items() if xx == x and j == i and ident.get((x, y - 1)) not in (i, None)]
                if not col or col[0] - tops.get(x, -99) < 3:
                    continue
                u = (x - (cx - w / 2 - gorge)) / w
                thick = 2 if 0.15 < u < 0.8 else 1
                for j in range(thick):
                    c = ramp('qc_snow', 7.0 - 1.4 * j - 0.6 * (gorge * (x - cx) > 0) + 0.5 * vnoise(x, j, 2.0, seed + 25))
                    put(im, x, col[0] + j, mix(c, hz, 0.7 * haze), cov[col[0] + j, x] if col[0] + j < N else 0)
    spruces(im, tops, spec)


def spruces(im, tops, spec):
    """Spruce along the headland's top: small dark points with a snow cap, in clumps with gaps."""
    pts, haze, side, seed = spec
    if haze > 0.7:
        return
    rnd = random.Random(seed + 50)
    big = haze < 0.2
    xs = sorted(tops)
    for x in xs:
        if vnoise(x, 0, 4.0, seed + 51) < 0.42:
            continue
        if rnd.random() < 0.35:
            continue
        y = tops[x]
        h = (rnd.choice((2, 3, 3, 4)) if big else rnd.choice((1, 2, 2)))
        for j in range(h):
            c = ramp('qc_saguenay_fir', 1.0 + 0.8 * (j == h - 1))
            put(im, x, y - 1 - j, mix(c, ramp('qc_dusk', 3.6), 0.55 * haze))
        put(im, x, y - h, mix(ramp('qc_snow', 6.0), ramp('qc_dusk', 4.0), 0.5 * haze), 0.6)


# ---- the ice and its streets

def street_dist(x, y):
    """How far (x, y) lies from a street's middle, in the street's own width: < 1 inside. Two streets: the front one
    across the panel, and the main one running from the front toward the fjord's far end."""
    d = depth(y)
    out = 9.0
    # the front street, across the village, rows 57-61
    out = min(out, abs(y + 0.5 - 59.2) / 2.4)
    # the main street, from the front's middle toward the far end
    if y > H + 1:
        mx = VPX + (31.0 - VPX) * d - 2.0 * d * d
        half = 0.6 + 4.5 * d
        out = min(out, abs(x + 0.5 - mx) / half)
    return out


# (centre x, centre row, half-length, half-height, seed)
BARE = [(15.5, 50.5, 3.6, 0.9, 71), (48.5, 44.2, 3.6, 0.8, 72), (60.0, 52.8, 3.8, 1.0, 73), (25.0, 35.4, 2.8, 0.6, 74)]


def ice(im, art):
    for y in range(H + 1, N):
        d = depth(y)
        for x in range(N):
            n = vnoise(x * 0.5, y * 1.6, 5.0, 61)
            step = 8.8 - 3.0 * d ** 0.8 + 1.0 * (n - 0.5)
            c = ramp('qc_snow', step)
            # the far end's gold, reflected down the middle of the ice
            g = math.exp(-((x + 0.5 - VPX) / (3.0 + 16 * d)) ** 2) * (1 - d) ** 1.4
            c = mix(c, ramp('qc_river', 9.4), 0.55 * g)
            s = street_dist(x, y)
            if s < 1.0:                              # packed snow: a touch warmer, with two lilac ruts
                c = mix(c, ramp('qc_snow', step + 0.6), 0.6)
            elif s < 1.6:                            # the ploughed bank, its crest lit
                c = ramp('qc_snow', step + 1.0 - 1.6 * (s - 1.0))
            put(im, x, y, c)
    # patches of bare ice the wind has swept clean, long and flat in perspective, a rose sheen from the sky on them
    for cx, cy, rx, ry, seed in BARE:
        for y in range(int(cy - ry - 1), int(cy + ry + 2)):
            for x in range(int(cx - rx - 2), int(cx + rx + 3)):
                u = ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 + 0.7 * (vnoise(x * 0.7, y * 2, 2.0, seed) - 0.5)
                if u < 1 and street_dist(x, y) > 1.6:
                    edge = u > 0.7
                    sheen = math.exp(-((y + 0.5 - cy + 0.3 * ry) / (0.45 * ry + 0.3)) ** 2)
                    c = ramp('qc_saguenay_ice', 3.8 - 0.9 * (y + 0.5 > cy) + 2.2 * sheen)
                    c = mix(c, ramp('qc_river', 8.6), 0.3 * sheen)
                    put(im, x, y, mix(c, ramp('qc_snow', 6.0), 0.35 if edge else 0.0))
    # ruts along the front street
    for x in range(N):
        for y, a in ((58, 0.3), (60, 0.35)):
            if vnoise(x, y, 3.0, 62) > 0.35:
                put(im, x, y, ramp('qc_snow', 4.2), a)


def tide_cracks(im, walls):
    """Along the walls' feet the tide has broken the ice: a line of blue ice heaved up, its top edge lit."""
    for x in range(N):
        for y in range(H + 2, N - 1):
            if walls[y, x] > 0.5 and walls[y + 1, x] <= 0.5:
                d = depth(y)
                put(im, x, y + 1, ramp('qc_saguenay_ice', 5.6 + 1.0 * vnoise(x, y, 2.0, 81)), 0.9)
                if d > 0.35:
                    put(im, x, y + 2, ramp('qc_saguenay_ice', 3.4), 0.55)


# ---- the huts

HUT_RAMPS = {'red': 'qc_saguenay_red', 'yellow': 'qc_saguenay_yellow', 'turq': 'qc_saguenay_turq',
             'lime': 'qc_saguenay_lime', 'orange': 'qc_saguenay_orange', 'blue': 'qc_saguenay_blue'}

# Each hut: x (front's left column), foot (its lowest row), w (front width), h (wall rows), roof (rows of gable or
# roof slope), kind ('gable': the gable end faces us; 'long': the long side faces us under a roof slope), colour,
# window (column offset on the front, or 's' on the side, or None), door (column offset on the front, or None), pipe
# (column offset of the stovepipe from the front's left).
HUTS = [
    # far
    dict(x=31, foot=34, w=3, h=2, roof=1, kind='gable', colour='orange', window=None, door=None, pipe=1),
    dict(x=36, foot=35, w=3, h=2, roof=1, kind='long', colour='blue', window=1, door=None, pipe=2),
    dict(x=26, foot=37, w=4, h=2, roof=2, kind='gable', colour='yellow', window='s', door=None, pipe=0),
    dict(x=40, foot=38, w=4, h=3, roof=1, kind='long', colour='red', window=2, door=None, pipe=0),
    dict(x=21, foot=40, w=5, h=3, roof=2, kind='long', colour='turq', window=2, door=None, pipe=3),
    dict(x=45, foot=42, w=5, h=3, roof=2, kind='gable', colour='lime', window='s', door=None, pipe=1),
    # middle
    dict(x=14, foot=46, w=7, h=4, roof=2, kind='long', colour='orange', window=3, door=1, pipe=5),
    dict(x=39, foot=47, w=6, h=4, roof=3, kind='gable', colour='yellow', window='s', door=2, pipe=1),
    dict(x=50, foot=51, w=7, h=4, roof=2, kind='long', colour='blue', window=3, door=5, pipe=1),
    # near
    dict(x=3, foot=57, w=10, h=6, roof=4, kind='gable', colour='red', window='s', door=6, pipe=2),
    dict(x=24, foot=56, w=8, h=6, roof=3, kind='gable', colour='turq', window='s', door=1, pipe=5),
    dict(x=46, foot=61, w=11, h=5, roof=3, kind='long', colour='lime', window=5, door=8, pipe=9),
]
HUT_A, HUT_B = 9, 10     # the dog's home, and the hut it visits


def hut_side(spec):
    """How many columns of the hut's side show, and which side: toward the fjord's far end."""
    cx = spec['x'] + spec['w'] / 2
    side = 1 if cx < VPX else -1
    n = max(1, int(round(abs(cx - VPX) * 0.07 + spec['w'] * 0.22)))
    return side, n


def hut_cells(spec):
    """The hut's pixels: {(x, y): part}, part one of front, side, roof, roofside, eave, gable, pipe, cap."""
    x0, foot, w, h, rf = spec['x'], spec['foot'], spec['w'], spec['h'], spec['roof']
    side, n = hut_side(spec)
    out = {}
    top = foot - h + 1                       # the wall's first row
    for y in range(top, foot + 1):
        for x in range(x0, x0 + w):
            out[(x, y)] = 'front'
    # the side wall: n columns beyond the front's edge, a plain rectangle (a wall that narrows reads as a fish's tail)
    ex = x0 + w if side > 0 else x0 - 1
    for i in range(n):
        x = ex + side * i
        for y in range(top, foot + 1):
            out[(x, y)] = 'side'
    if spec['kind'] == 'gable':
        # the gable: a triangle on the front; the roof's snow along its rakes, thick on the lit side
        cx = x0 + (w - 1) / 2
        for j in range(1, rf + 1):
            y = top - j
            half = (w / 2 + 0.5) * (1 - j / (rf + 1))
            for x in range(x0 - 1, x0 + w + 1):
                if abs(x - cx) <= half + 0.01:
                    out[(x, y)] = 'gable'
        # the rakes
        for x in range(x0 - 1, x0 + w + 1):
            for y in range(top - rf - 1, top):
                if out.get((x, y)) == 'gable':
                    if out.get((x, y - 1)) != 'gable':
                        out[(x, y)] = 'roof'
        for x in (x0 - 1, x0 + w):
            out[(x, top)] = 'eave'
        # the roof over the side: the snowy slope from the ridge back to the eave, square, with no notch
        for i in range(n):
            x = ex + side * i
            for y in range(top - rf, top):
                out[(x, y)] = 'roofside'
    else:
        # a long side under a roof slope: the slope's snow above the wall, a dark eave line under it
        for j in range(1, rf + 1):
            y = top - j
            for x in range(x0 - 1 + (j - 1) // 2, x0 + w + 1 - (j - 1) // 2):
                out[(x, y)] = 'roof'
        for x in range(x0 - 1, x0 + w + 1):
            out[(x, top - 1)] = 'eave'
        # the end wall on the side: the rectangle of the side wall with a small gable on top, peaked in its middle,
        # under the roof's snowy end; square shoulders, never a wedge narrowing to a point
        m = (n - 1) / 2
        for i in range(n):
            x = ex + side * i
            g = max(0, rf - 1 - int(round(abs(i - m))))
            for y in range(top - g, top):
                out[(x, y)] = 'gable'
            out[(x, top - g - 1)] = 'roof'
    # the stovepipe
    px = x0 + spec['pipe']
    roof_top = min(y for (x, y), p in out.items() if x == px) if any(x == px for (x, y) in out) else top
    ph = 1 if h <= 3 else 2
    for y in range(roof_top - ph, roof_top):
        out[(px, y)] = 'pipe'
    out[(px, roof_top - ph - 1)] = 'cap' if h >= 5 else 'pipe'
    return out


def pipe_top(spec):
    cells = hut_cells(spec)
    px = spec['x'] + spec['pipe']
    y = min(y for (x, y), p in cells.items() if p in ('pipe', 'cap'))
    return px, y


def window_cells(spec):
    """The hut's one window: on the front at its offset, or on the side wall's middle. 1 px on a far hut, 2 tall on a
    near one; never two side by side."""
    x0, foot, w, h = spec['x'], spec['foot'], spec['w'], spec['h']
    top = foot - h + 1
    win = spec['window']
    if win is None:
        return []
    tall = 2 if h >= 5 else 1
    wide = 2 if h >= 6 and win != 's' else 1
    wy = top + (1 if h >= 4 else 0)
    if win == 's':
        side, n = hut_side(spec)
        if n < 1:
            return []
        ex = x0 + w if side > 0 else x0 - 1
        x = ex + side * min(n - 1, max(0, n // 2))
        return [(x, wy + 1 + j) for j in range(tall)] if n >= 2 else [(x, wy + 1)]
    return [(x0 + win + i, wy + j) for i in range(wide) for j in range(tall)]


def door_cells(spec):
    x0, foot, h = spec['x'], spec['foot'], spec['h']
    if spec['door'] is None:
        return []
    dh = min(h - 1, 5)
    dw = 2 if h >= 5 else 1
    return [(x0 + spec['door'] + i, foot - j) for i in range(dw) for j in range(dh)]


def hut(im, spec, art):
    r = HUT_RAMPS[spec['colour']]
    cells = hut_cells(spec)
    side, n = hut_side(spec)
    d = depth(spec['foot'])
    haze = 0.35 * (1 - d) ** 2
    hz = mix(ramp('qc_snow', 6.0), ramp('qc_river', 8.0), 0.4)
    # a soft blue shadow on the snow at the hut's foot, falling toward us
    for (x, y), p in list(cells.items()):
        if p in ('front', 'side') and (x, y + 1) not in cells:
            for j, a in ((1, 0.55), (2, 0.25)):
                put(im, x + (1 if j == 2 else 0) * side, y + j, ramp('qc_snow', 3.0), a * (0.4 + 0.6 * d))
    for (x, y), p in cells.items():
        if p == 'front':
            plank = 0.35 if (y - spec['foot']) % 2 == 0 and spec['h'] >= 4 else 0.0
            c = ramp(r, 6.2 - plank + 0.5 * (x == spec['x']))
        elif p == 'side':
            c = ramp(r, 3.6 - 0.3 * ((x * 7 + y) % 2))
        elif p == 'gable':
            c = ramp(r, 5.4)
        elif p == 'roof':
            c = ramp('qc_snow', 9.6 if (side < 0 or x <= spec['x'] + spec['w'] / 2) else 8.4)
        elif p == 'roofside':
            c = ramp('qc_snow', 7.4)
        elif p == 'eave':
            c = ramp('qc_saguenay_wood', 1.5)
        elif p == 'pipe':
            c = ramp('qc_saguenay_wood', 2.0)
        elif p == 'cap':
            c = ramp('qc_saguenay_wood', 2.6)
        put(im, x, y, mix(c, hz, haze))
    # the eave's dark line under a long roof's snow, so the pale roof stands off the wall
    for (x, y), p in cells.items():
        if p == 'roof' and cells.get((x, y + 1)) in ('front', 'side'):
            put(im, x, y + 1, ramp(r, 2.4))
    for (x, y) in door_cells(spec):
        put(im, x, y, ramp(r, 2.4) if x == door_cells(spec)[0][0] else ramp(r, 2.0))
    for i, (x, y) in enumerate(window_cells(spec)):
        put(im, x, y, ramp('qc_window', 8.6 - 1.2 * (y > window_cells(spec)[0][1])))


# ---- lamp posts and the snowmobile

LAMPS = [(20, 55, 6), (36, 44, 4)]     # (column, foot row, height)


def lamp_post(im, spec):
    x, foot, h = spec
    for y in range(foot - h + 1, foot + 1):
        put(im, x, y, ramp('qc_saguenay_wood', 2.0))
    top = foot - h
    if h >= 5:
        # a lantern of three by two, warm, under a one-pixel cap: no dark crossbar, so never a T
        put(im, x, top - 2, ramp('qc_saguenay_wood', 2.0))
        for i, c in enumerate(('#FFB860', '#FFF4CC', '#FFB860')):
            put(im, x - 1 + i, top - 1, c)
        for i, c in enumerate(('#E8844C', '#FFD27A', '#E8844C')):
            put(im, x - 1 + i, top, c)
    else:
        put(im, x, top - 1, ramp('qc_saguenay_wood', 1.4))
        put(im, x, top, '#FFE6A0')
    # the warm pool on the snow
    r = 2.0 + 0.6 * h
    for y in range(foot - 1, foot + 3):
        for xx in range(int(x - r - 1), int(x + r + 2)):
            dd = math.hypot((xx + 0.5 - x - 0.5) / r, (y + 0.5 - foot - 0.5) / 1.6)
            if dd < 1 and not (xx == x and y <= foot):
                put(im, xx, y, ramp('qc_lamp', 8.4), 0.45 * (1 - dd) ** 1.5)


def halo(im, spec, art):
    x, foot, h = spec
    cy = foot - h
    for y in range(cy - 5, cy + 6):
        for xx in range(x - 5, x + 6):
            d = math.hypot(xx - x, (y - cy) * 1.1) / (4.0 + 0.4 * h)
            if 0 < d < 1 and not (abs(xx - x) <= 1 and cy - 1 <= y <= cy):
                put(im, xx, y, '#FFC878', 0.32 * (1 - d) ** 2)


SLED = ['...wk...',
        '..rrkkk.',
        '.rrrRRRR',
        's..fTTTT',
        '.ss.....']


def snowmobile(im, x0, y0, art):
    """A small parked snowmobile seen from the side, nose to the left: a red cowl with a dark windscreen, a black seat,
    a ski under the nose and a track under the seat. No marks of any kind."""
    legend = {'w': '#9AB0E0', 'k': '#1A1430', 'r': ramp('qc_saguenay_blue', 6.4), 'R': ramp('qc_saguenay_blue', 4.0),
              'f': ramp('qc_saguenay_wood', 1.6), 's': ramp('qc_saguenay_wood', 2.6), 'T': ramp('qc_saguenay_wood', 1.2)}
    for j, row in enumerate(SLED):
        for i, ch in enumerate(row):
            if ch in legend:
                put(im, x0 + i, y0 + j, legend[ch])
    for i in range(8):
        put(im, x0 + i, y0 + 5, ramp('qc_snow', 3.0), 0.45)


# ---- the still picture

_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        sky(im, art)
        far_hills(im)
        ice(im, art)
        walls = np.zeros((N, N))
        for spec in headlands(art):
            wall(im, spec)
            walls = np.maximum(walls, cover(spec[0]))
        tide_cracks(im, walls)
        for spec in sorted(LAMPS, key=lambda s: s[1]):
            halo(im, spec, art)
        order = sorted(range(len(HUTS)), key=lambda i: HUTS[i]['foot'])
        lamps = sorted(LAMPS, key=lambda s: s[1])
        for i in order:
            for spec in [l for l in lamps if l[1] < HUTS[i]['foot']]:
                lamp_post(im, spec)
                lamps.remove(spec)
            hut(im, HUTS[i], art)
        for spec in lamps:
            lamp_post(im, spec)
        snowmobile(im, 34, 56, art)
        _STILL[art] = im
    return _STILL[art]


# ---- the moving things: smoke, the door's glow, the dog, the figure, flakes

def still_fade(x, y, art):
    """How much a moving thing may show at (x, y): nothing beside the clock on the face, fading over three pixels."""
    if art:
        return 1.0
    side = max(0.0, 9.5 - x, x - 54.5)
    return min(1.0, max(side / 3, (y - 27.5) / 3 if y > 27.5 else 0.0))


def smoke(im, spec, p, art, seed):
    """Smoke rising from a stovepipe into the still air: one soft unbroken column, dense and pale at the pipe, widening
    and thinning as it climbs, its curls drifting up half a row a pose (16 rows a loop, so the pattern repeats each
    loop), the whole plume swelling and thinning once a loop and leaning a little as it thins."""
    cx, top = pipe_top(spec)
    cx += 0.5
    d = depth(spec['foot'])
    hgt = (4 + 18 * d) * (1.35 if art else 1.0)
    w0 = 0.35 + 0.45 * d
    rise = 0.5 * p
    swell = 0.86 + 0.14 * math.cos(2 * math.pi * (p / POSES + seed * 0.13))
    lean_dir = 1 if seed % 2 else -1
    for y in range(max(0, int(top - hgt)), int(top)):
        up = top - y
        w = w0 + 0.09 * up
        lean = lean_dir * 0.006 * up * up
        drift = 0.6 * math.sin(2 * math.pi * ((y + rise) / 16.0 + seed * 0.3))
        mid = cx + lean + drift * smoothstep(up / 8)
        curl = 0.78 + 0.22 * math.cos(2 * math.pi * ((y + rise) / 8.0 + seed * 0.21))
        fade = smoothstep((up + 0.6) / 1.6) * (1 - smoothstep((up - 0.3 * hgt) / (0.7 * hgt)))
        for x in range(int(mid - w - 2), int(mid + w + 3)):
            dd = abs(x + 0.5 - mid) / (w + 0.35)
            a = math.exp(-2.2 * dd * dd) * curl * fade * swell * (0.3 + 0.62 * d) * still_fade(x, y, art)
            if a < 0.04:
                continue
            # pale over the dark walls, a lilac-grey veil over the pale ice: smoke against what is behind it
            under = float(im[y, x] @ np.array([0.299, 0.587, 0.114])) / 255.0 if 0 <= x < N else 0.5
            lit = smoothstep((mid - (x + 0.5)) / w * 0.8 + 0.4)
            c = ramp('qc_snow', 9.2 - 5.6 * smoothstep((under - 0.45) / 0.35) - 1.0 * smoothstep(up / 14))
            c = mix(c, ramp('qc_dusk', 7.6), 0.25 * lit)
            put(im, x, y, c, a)


def door_level(p):
    """0 shut .. 1 wide open and glowing: the turquoise hut's door opens at pose 14 and shuts by pose 27."""
    return {14: 0.33, 15: 0.66, 16: 1.0, 17: 1.0, 18: 1.0, 19: 1.0, 20: 1.0, 21: 1.0, 22: 1.0, 23: 1.0,
            24: 1.0, 25: 0.66, 26: 0.33}.get(p, 0.0)


def door(im, p, art):
    lv = door_level(p)
    if lv <= 0:
        return
    spec = HUTS[HUT_B]
    cells = door_cells(spec)
    r = HUT_RAMPS[spec['colour']]
    for (x, y) in cells:
        shut = ramp(r, 2.4)
        # dark wood, through a dark rose, to amber with a pale core low in the doorway
        lit = ramp('qc_window', 1.2 + 6.0 * lv + (0.8 if y >= spec['foot'] - 2 else 0.0) * lv)
        put(im, x, y, mix(shut, lit, smoothstep(lv * 3.0)))
    # the warm light spilling onto the snow in front of the door
    x0 = cells[0][0]
    foot = spec['foot']
    for y in range(foot + 1, foot + 4):
        for x in range(x0 - 2, x0 + 4):
            dd = math.hypot((x + 0.5 - x0 - 1.0) / 2.6, (y - foot - 0.5) / 2.2)
            if dd < 1:
                put(im, x, y, ramp('qc_lamp', 8.6), 0.55 * lv * (1 - dd) ** 1.2)


# The dog, side view facing right, 8 x 5: H head, M its long square muzzle, b the dusk-lit back, B the body, L legs, T
# the tail held out. No eye, no pointed ears, no tall tail.
DOG = {
    'stand': ['.....HH.',
              '.....HHM',
              'T.bbbbH.',
              '.BBBBB..',
              '.L...L..'],
    'trotA': ['.....HH.',
              '.....HHM',
              'T.bbbbH.',
              '.BBBBB..',
              'L.....L.'],
    'trotB': ['.....HH.',
              '.....HHM',
              'T.bbbbH.',
              '.BBBBB..',
              '..L.L...'],
    'wag':   ['.....HH.',
              'T....HHM',
              '.bbbbbH.',
              '.BBBBB..',
              '.L...L..'],
    'sniff': ['........',
              'T.......',
              '.bbbbb..',
              '.BBBBBHH',
              '.L...LHM'],
}
DOG_LEGEND = {'H': '#2E2032', 'M': '#5C4244', 'b': '#4C3846', 'B': '#2A1C2C', 'L': '#22162A', 'T': '#3A2A38'}
DOG_FOOT = 62


def dog_at(p):
    """The dog's left column, its pose and the way it faces (+1 right, -1 left) at pose p: at home by the red hut,
    a turn, eight trotting steps to the turquoise hut's door, a sniff, a wag at the figure, eight steps home."""
    if p <= 2 or p >= 30:
        return 10, 'stand', -1
    if p == 3:
        return 10, 'stand', 1
    if p <= 11:
        return 10 + (p - 3), ('trotA' if p % 2 else 'trotB'), 1
    if p == 12:
        return 18, 'stand', 1
    if p <= 17:
        return 18, 'sniff', 1
    if p <= 21:
        return 18, ('wag' if p % 2 else 'stand'), 1
    return 18 - (p - 21), ('trotA' if p % 2 else 'trotB'), -1


def dog(im, p, art):
    x0, pose, face = dog_at(p)
    rows = DOG[pose]
    y0 = DOG_FOOT - len(rows) + 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in DOG_LEGEND:
                x = x0 + (i if face > 0 else len(row) - 1 - i)
                put(im, x, y0 + j, DOG_LEGEND[ch])
    # its shadow on the snow
    for i in range(1, 7):
        x = x0 + (i if face > 0 else 7 - i)
        put(im, x, DOG_FOOT + 1, ramp('qc_snow', 3.0), 0.35)


# The figure, 2 px wide in every row: a yellow toque, a face with dark hair at the back, a navy coat, dark trousers.
PERSON = ['tt', 'hs', 'cc', 'cc', 'pp']
PERSON_LEGEND = {'t': '#FF4A5A', 'h': '#3A2430', 's': '#E8B08C', 'c': '#2C3C8C', 'p': '#1C1A36'}


def person_at(p):
    """Where the figure stands at pose p (left column, foot row), or None while it is inside."""
    spec = HUTS[HUT_B]
    dx = door_cells(spec)[0][0]
    foot = spec['foot']
    if p == 17 or p == 23:
        return dx, foot                          # in the doorway
    if 18 <= p <= 22:
        return dx + 2, foot + 1                  # out on the snow beside the door
    return None


def person(im, p, art):
    at = person_at(p)
    if not at:
        return
    x0, foot = at
    y0 = foot - len(PERSON) + 1
    for j, row in enumerate(PERSON):
        for i, ch in enumerate(row):
            put(im, x0 + i, y0 + j, PERSON_LEGEND[ch])
    if at[1] > HUTS[HUT_B]['foot']:
        put(im, x0, foot + 1, ramp('qc_snow', 3.0), 0.4)
        put(im, x0 + 1, foot + 1, ramp('qc_snow', 3.0), 0.4)


def flakes(depth_):
    rnd = random.Random(240 + depth_)
    period, count = ((32, 6), (64, 4))[depth_]
    return [((i + .8 * rnd.random()) * N / count, rnd.random(), rnd.uniform(.8, 2.0), rnd.random(), period)
            for i in range(count)]


FLAKES = [flakes(0), flakes(1)]


def snow(im, p, depth_, art):
    for x0, ph, sway, sp, period in FLAKES[depth_]:
        y = (ph + p / POSES) * period - period
        while y < N + 2:
            x = x0 + sway * math.sin(2 * math.pi * (y / 40 + sp))
            rows = ['o'] if depth_ == 0 else (['oo', 'o.'] if int(x0) % 2 else ['o', 'o'])
            for q, (_, a) in pk.part_cover(rows, {'o': '#FFFFFF'}, x % N, y).items():
                put(im, *q, '#A8B0E8' if depth_ == 0 else '#E4E4FA', a * (.5 if depth_ == 0 else .8) * still_fade(*q, art))
            y += period


def frame_at(p, art):
    im = still(art).copy()
    snow(im, p, 0, art)
    for i, spec in enumerate(HUTS):
        smoke(im, spec, p, art, i)
    door(im, p, art)
    dog(im, p, art)
    person(im, p, art)
    snow(im, p, 1, art)
    return im


def frame(k, art):
    return frame_at(beat(k), art)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(POSES)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'village')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
