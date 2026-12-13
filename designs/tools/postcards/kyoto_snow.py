"""kyoto-snow: Golden Pavilion in Snow, a spare design of Winter Postcards (undated).

The picture. Soft grey-lilac snowfall light. A three-storey pavilion, in the manner of Kyoto's golden temple hall,
stands at the edge of a still pond: two upper storeys in gold leaf, a ground floor of dark timber and white plaster, a
little porch over the water, and broad, gently curved roofs under thick snow. The pond is black-green and holds the
whole picture upside down, darker and softer. Round it stand pines with snow on their flat tiers, capped rocks and a dim
wooded hill. It is drawn from the building's shapes, from no photograph; the roof's tip is a plain gold finial.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on one shared beat: of every three frames two may change and
the third holds (`pose`). A gap in the cloud has warmed the gold, and it eases back. A long cushion of snow lets go of
the middle roof, slides off, breaks into soft lumps and puffs on the bank; broad rings cross the pond and the golden
reflection sways and comes to rest. A grey heron on one leg, its neck folded in an S and snow on its own head and back,
stretches to look up at the roof, looks at its snow, shakes it off in two dignified shakes and changes legs. Then the
gold warms again while new snow settles on the bare roof and on the heron, which shifts back to its first leg, until
all is as it was.

The pavilion (`pavilion`) is drawn from a few numbers for each version (`ART`, `FACE`): the front, and a narrow side in
shade at the right. The pond mirrors the scene in colours of its own (`mirrored`), so that snow and sky lie dark in it
and only the gold stays bright. The sway is the kit's reflection() with an amplitude that rises and dies away.

Flakes run down fixed, gently winding lines, each a spacing behind the next, and move one spacing a loop, at sub-pixel
places: a flake takes several frames over a pixel and no pixel sees two in a row.

The face. The same view from farther off: the roof's tip is at row 28, under the clock, with pines at both sides.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise, near_calm  # noqa: E402

SLUG = 'kyoto-snow'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Golden Pavilion in Snow", "category": "creative",
        "description": "A golden pavilion and its reflection in a still winter pond, where a heron waits out the snow "
                       "until the roof lets go of its own. #japan #winter #pixelart"}

pk.register_ramps({name: pk.make_ramp(keys) for name, keys in {
    'wp_kyoto_gold': ['#3A1C1E', '#7C4218', '#C07C18', '#F0B62A', '#FFDE5C', '#FFF6B8'],
    'wp_kyoto_snow': ['#5C5C8C', '#8886B4', '#B4B2D4', '#DEDAEA', '#FFFAF0'],
    'wp_kyoto_pine': ['#10242C', '#1C3C3A', '#34584A', '#587A60'],
    'wp_kyoto_rock': ['#1E2234', '#383C52', '#5E6078', '#9490A4'],
    'wp_kyoto_wood': ['#1C141E', '#3A2626', '#5E4034', '#8C6448']}.items()})

SKY = [(0, '#B2AECA'), (12, '#BEBAD2'), (26, '#CCC6D8'), (40, '#D8D0DC'), (63, '#D8D0DC')]
POND = [(0, '#183430'), (8, '#0F2A28'), (24, '#081C1C')]             # by rows below the waterline

# Each version's numbers. A roof: middle column, top row, eave row, half width at the top and at the eave, how far the
# tips turn up. A storey: first and last row, first column, the corner where the side begins, last column.
ART = dict(water=39, squash=0.70, finial=(35, 1),
           roofs=dict(top=(35.5, 5, 11, 1.0, 13.5, 1.6), middle=(35.5, 18, 23, 9.0, 19.5, 1.6), porch=(56.5, 28, 32, 1.0, 6.0, 1.0)),
           third=(12, 18, 27, 40, 44), second=(24, 29, 21, 45, 50), ground=(31, 36, 22, 45, 50), porch=(33, 38, 52, 60),
           ridge=[(0, 15), (8, 12), (16, 13), (26, 18), (40, 20), (50, 17), (58, 13), (63, 14)],
           bank=[(0, 33), (10, 34), (20, 36), (48, 36), (63, 35)], cushion=(16, 28), lands=(17, 36),
           heron=(4, 42), pines=[(5, 37, 1.0, 1, 5), (61, 35, 0.9, -1, 3)])
FACE = dict(water=52, squash=0.50, finial=(35, 28),
            roofs=dict(top=(35.5, 30, 33, 1.0, 10.5, 1.0), middle=(35.5, 38, 41, 7.0, 15.5, 1.0), porch=(53.0, 45, 48, 1.0, 5.5, 0.8)),
            third=(34, 38, 29, 39, 42), second=(42, 46, 24, 43, 47), ground=(48, 50, 25, 43, 47), porch=(49, 51, 49, 57),
            ridge=[(0, 27), (9, 30), (18, 33), (30, 37), (44, 36), (54, 32), (63, 28)],
            bank=[(0, 47), (12, 48), (22, 50), (48, 50), (63, 48)], cushion=(20, 29), lands=(19, 50),
            heron=(4, 51), pines=[(4, 50, 1.0, 1, 5), (61, 49, 0.9, -1, 3)])


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def line_of(points):
    xs, ys = zip(*points)
    return lambda x: float(np.interp(x, xs, ys))


def snow(s):
    return shade('wp_kyoto_snow', s)


def gold(s):
    return shade('wp_kyoto_gold', s)


# ---- the story's numbers, by pose

SLIDE = 7                                                            # the cushion lets go
LAND = 11


def warmth(p):
    """The gap in the cloud, 0..1: open at the loop's join, closed while the snow falls."""
    return max(smoothstep((6 - p) / 5.0), smoothstep((p - 21) / 7.0))


def grown(p):
    """How far new snow has covered the bare strip of the roof, 0..1."""
    return 1.0 if p < SLIDE else smoothstep((p - 13) / 18.0)


# ---- the still picture behind the pavilion

def hill(f, L):
    """A dim wood on a hill: rows of round crowns, each paler and higher than the one before it."""
    ridge = line_of(L['ridge'])
    for j in range(7):
        tone = mix('#9C9CBA', '#5C6680', min(1.0, j / 4.0))
        for x in range(N):
            at = (x + 2.6 * j) / 4.6
            i, u = int(at), at % 1 * 2 - 1
            top = ridge(x) + 4.6 * j - 2.4 * math.sqrt(max(0, 1 - u * u)) - 2.6 * noise(i, j, 3)
            for y in range(int(round(top)), L['water']):
                d = y - top
                f[(x, y)] = mix(tone, '#DAD6E6', 0.62 if d < 1 and u < 0.5 else 0.26 if d < 2 else 0.0)


def bank(f, L):
    edge = line_of(L['bank'])
    for x in range(N):
        top = edge(x) + 0.9 * (vnoise(x, 1, 5, 5) - 0.5)
        for y in range(int(round(top)), L['water']):
            d = L['water'] - 1 - y
            f[(x, y)] = snow(9.4 if y - top < 1 else 8.2) if d > 0 else snow(5.0) if vnoise(x, 2, 2.6, 6) > 0.42 else shade('wp_kyoto_rock', 3.5)


# a pine's pads: (columns from the trunk, rows above the foot, half width, half height); from the top down
PADS = [(-1.5, 21, 4.2, 1.9), (3.5, 17, 5.0, 2.0), (-4, 13.5, 5.4, 2.1), (4.2, 9.5, 5.6, 2.2), (-3, 6.5, 4.6, 1.8)]


def pine(f, x0, foot, size, side, pads):
    """An old garden pine: a bending trunk and flat, rounded pads, each under its own snow."""
    for j in range(int(21 * size)):
        x = x0 + side * 1.5 * math.sin(j / (4.2 * size))
        for i in (0, 1):
            f[(int(round(x)) + i, foot - j)] = shade('wp_kyoto_wood', 4.5 - 2 * i)
    for n, (dx, up, w, h) in enumerate(PADS[:pads]):
        cx, cy, w, h = x0 + side * dx * size, foot - up * size, w * size + 0.4, h * size + 0.8
        for y in range(int(cy - h - 2), int(cy + h + 2)):
            for x in range(int(cx - w - 1), int(cx + w + 2)):
                u, v = (x + 0.5 - cx) / w, (y + 0.5 - cy) / h
                if v > 0:
                    v *= 1.25 + 0.5 * noise(x, n, 8)
                if u * u + v * v < 1:
                    f[(x, y)] = snow(9.6 if v < -0.45 and u < 0.45 else 7.6) if v < 0.02 - 0.3 * noise(x, n, 9) else \
                        shade('wp_kyoto_pine', 5.0 - 3.5 * v - 1.6 * u)


def boulder(f, lumps):
    """A rock in the pond, of a few lumps (column, foot row, half width, height), back to front, each under its own snow."""
    for cx, foot, w, h in lumps:
        for x in range(math.ceil(cx - w), math.floor(cx + w) + 1):
            u = (x - cx) / (w + 0.4)
            top = foot + 0.5 - h * (1 - abs(u) ** 2.6) ** 0.6
            for y in range(int(round(top)), foot + 1):
                d = y - top
                deep = 1.5 if u < 0.35 else 0.9
                f[(x, y)] = snow(9.6 if u < 0.1 else 7.2) if d < deep and abs(u) < 0.74 else \
                    shade('wp_kyoto_rock', (6.4 if u < -0.3 else 4.2 if u < 0.4 else 2.4) - 0.5 * d)
                if y == foot:
                    f[(x, y)] = shade('wp_kyoto_rock', 1.6)


# ---- the pavilion

def roof_line(G, x, seed):
    """A roof's snow at a column: how far out it lies (0 the ridge, 1 the tip), its surface and its last row."""
    cx, top, eave, flat, half, lift = G
    s = max(0.0, (abs(x - cx) - flat) / (half - flat))
    surface = top + (eave - 1.6 - top) * (1 - (1 - s) ** 1.75) - lift * s ** 4
    surface += 0.7 * (vnoise(x, seed, 4.0, 31) - 0.5) + (0.9 if s > 0.96 else 0)
    return s, surface, eave - int(round(lift * s ** 4))


def roof(f, G, warm, bare=None, seed=0):
    """A broad curved roof under snow. bare: (first column, last column, how much of it is covered again)."""
    cx, top, eave, flat, half, lift = G
    for x in range(math.ceil(cx - half), math.floor(cx + half) + 1):
        s, surface, line = roof_line(G, x, seed)
        for y in range(int(round(surface)), line + 1):
            t = (y - surface) / max(1.0, eave - top)
            corner = cx + flat * 0.6 + (half * 0.66 - flat * 0.6) * min(1.0, (y - top + 0.5) / (eave - top))
            step = 9.8 if y - surface < 1 else 8.6 - 2.0 * t
            if x > corner:
                step = 6.4 if y - surface < 1 else 4.8 - 0.8 * t
            if y == line:
                step -= 1.8
            c = snow(step)
            if bare and bare[0] <= x <= bare[1] and bare[2] < 1 and y - surface >= -0.5:
                left = 1.0 if y - surface < 0.5 and vnoise(x, 1, 2.5, 33) > 0.5 else 0.45 if x >= bare[1] - (y % 2) else 0.0
                c = mix(shade('wp_kyoto_wood', 6.6 if y % 2 else 5.0), c, max(left, smoothstep((1.7 * bare[2] - vnoise(x, y, 2.2, 34) - 0.12 * (line - y)) / 0.6)))
            f[(x, y)] = c
        # the eave's underside: gold rafters over deep shade
        if s < 0.97:
            f[(x, line + 1)] = gold((4.6 if x % 2 else 2.6) + warm * 0.6)


def storey(f, G, warm, span, lattice):
    """One gold storey: narrow panels between posts `span` apart, deep amber under the eave, lit from below by the snow.
    lattice: how many rows of darker gold openwork each panel has at its top."""
    y0, y1, x0, corner, x1 = G
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            t = (y - y0) / max(1, y1 - y0)
            s = 4.6 + 3.2 * smoothstep(t * 1.5)
            if y - y0 - 2 < lattice:
                s -= 1.6
            if x in (x0, x1) or (x - x0) % span == 0 or x == corner:
                s = 4.4 + 1.2 * t + (1.6 if x == x0 else 0)
            if x > corner:
                s -= 2.5
            f[(x, y)] = gold(s + warm * (0.8 + 0.8 * t))


def pavilion(f, L, p, big):
    warm = warmth(p)
    R = L['roofs']
    # the ground floor: timber posts, white plaster, dark openings
    y0, y1, x0, corner, x1 = L['ground']
    for x in range(x0 - 2, x1 + 4):
        for y in range(y1 + 1, L['water']):                          # the stone it stands on
            f[(x, y)] = snow(8.6) if y == y1 + 1 and big else shade('wp_kyoto_rock', 5.2 - 1.4 * (x > corner) - 1.2 * (vnoise(x, y, 2, 14) > 0.6))
    n = 5 if big else 4
    w = (corner - x0) / n
    for x in range(x0, x1 + 1):
        b, u = int((x - x0) / w), (x - x0) % w
        for y in range(y0, y1 + 1):
            if x in (x0, corner, x1) or u < 1 and x < corner or y == y0:
                c = shade('wp_kyoto_wood', 4.6 if x < corner else 2.6)
            elif x > corner:
                c = snow(3.2)
            elif b in (0, n - 1):
                c = snow(7.8 - 1.6 * (y == y0 + 1))
            else:
                c = mix(shade('wp_kyoto_wood', 1.6), gold(4.5), 0.14 + 0.22 * (y - y0) / (y1 - y0))
            f[(x, y)] = c
    storey(f, L['second'], warm, 4 if big else 5, 2 if big else 0)
    y0, y1, x0, corner, x1 = L['second']
    for x in range(x0 - 2, x1 + 3):                                  # the balcony: a gold rail, its snow, its shade
        f[(x, y1)] = gold((7.4 if x <= corner else 4.2) + warm)
        if big:
            if (x - x0) % 4 == 2:
                f[(x, y1 - 1)] = gold((6.0 if x <= corner else 3.8) + warm)
        f[(x, y1 + 1)] = gold(2.6 if x <= corner else 1.2)
    storey(f, L['third'], warm, 3 if big else 5, 1 if big else 0)
    a, z = L['cushion']
    bare = (a, z, grown(p)) if p >= SLIDE else None
    roof(f, R['middle'], warm, bare, 2)
    roof(f, R['top'], warm, None, 1)
    # the little porch over the water
    y0, y1, x0, x1 = L['porch']
    for x in (x0, x1):
        for y in range(y0, y1 + 1):
            f[(x, y)] = shade('wp_kyoto_wood', 4.4 if x == x0 else 3.0)
    for x in range(x0, x1 + 1):
        f[(x, y1 - 1)] = shade('wp_kyoto_wood', 6.0)
    roof(f, R['porch'], warm, None, 3)
    x, y = L['finial']                                               # a gold drop on the roof's tip, with no arms
    for j, row in enumerate([".a", "aa", "aA", ".A"] if big else ["aa", "aA"]):
        pk.sprite(f, x, y + j, [row], {'a': gold(8.2 + warm), 'A': gold(5.4 + warm)})


def cushion(f, L, p):
    """The long cushion on its way: it slips down along the roof's own slope, tips over the edge, and breaks into three
    soft lumps before it lands. Its lower edge is rounded and uneven, with a lilac underside."""
    d = p - SLIDE
    if not 0 <= d < LAND - SLIDE:
        return
    a, z = L['cushion']
    G = L['roofs']['middle']
    big = L is ART
    rows = {}                                                        # column: the snow's top and bottom there
    if d < 2:
        down, out = [(1.6, 1), (4.4, 2)][d] if big else [(1.2, 1), (3.0, 2)][d]
        for x in range(a, z + 1):
            u = (x - a + 0.5) / (z - a + 1) * 2 - 1
            h = (4.4 if big else 3.4) * (1 - abs(u) ** 2.4) ** 0.55 * (0.74 + 0.5 * vnoise(x, d, 2.6, 41))
            y = roof_line(G, x, 2)[1] + down + 0.7 * u * u
            rows.setdefault(x - out, []).append((y, y + max(1.0, h)))
    else:
        fall = L['lands'][1] - G[2]
        size = 1.0 if big else 0.8
        for cx, dy, w, h in [(-4.4, 1.3, 2.8, 4.4), (0.5, 0.1, 2.6, 5.2), (4.7, -1.2, 2.2, 3.8)]:
            mid = (a + z) / 2.0 - 2 + cx * size * (0.92 if d == 2 else 1.32)
            y = G[2] + fall * (0.30 if d == 2 else 0.66) + dy * (0.8 if d == 2 else 1.7)
            for x in range(math.ceil(mid - w * size), math.floor(mid + w * size) + 1):
                half = h / 2 * size * math.sqrt(max(0.0, 1 - ((x - mid) / (w * size + 0.35)) ** 2))
                rows.setdefault(x, []).append((y - half, y + half))
    for x, spans in rows.items():
        for y0, y1 in spans:
            top, last = int(round(y0)), max(int(round(y0)), int(round(y1)) - 1)
            for y in range(top, last + 1):
                f[(x, y)] = snow(9.8 if y == top and last > top else 4.6 if y == last else 8.0)


def puff(f, L, p):
    """Where it lands: a soft cloud that widens and is gone, and a mound that sinks into the bank."""
    d = p - LAND
    if d < 0:
        return
    cx, cy = L['lands']
    m = 1 - smoothstep((d - 2) / 14.0)
    for x in range(cx - 7, cx + 8):
        h = 2.6 * (1 - ((x - cx) / 7.5) ** 2) * m
        for y in range(int(round(cy + 1 - h)), cy + 2):
            f[(x, y)] = snow(9.6 if y - (cy + 1 - h) < 1 else 8.0)
    if d < 8:
        r, a = 5.2 + 1.5 * d ** 0.8, 0.95 * (1 - d / 8.0)
        for x in range(N):
            for y in range(cy - 14, L['water']):
                q = math.hypot((x - cx + 0.9 * d) / (r * 1.35), (y - cy + 1.5 + 0.5 * d) / (r * 0.85)) + 0.5 * (vnoise(x, y + d, 3, 61) - 0.5)
                if q < 1 and (x, y) in f:
                    f[(x, y)] = mix(f[(x, y)], '#FBF6F2', a * smoothstep((1 - q) * 2.2))


# ---- the pond

def mirrored(scene, gold_cells, house, L):
    """The scene in the pond's colours: snow and sky sink into the dark water, the gold stays bright."""
    out = {}
    for (x, y), c in scene.items():
        if y < L['water']:
            out[(x, y)] = mix(c, '#4A3412', 0.10) if (x, y) in gold_cells else mix(c, '#102E2E', 0.46 if (x, y) in house else 0.82)
    return out


def ring_at(x, y, p, L):
    """The rings' light at a place, -1..1: three broad low waves that leave the bank and cross the pond."""
    cx, cy = L['lands'][0], L['water'] - 1
    d = math.hypot((x - cx) / 2.3, (y - cy) / (1.0 if L is ART else 0.7))
    t = p - LAND + 0.5
    front = 1.75 * t
    if t <= 0 or d > front + 1.5:
        return 0.0
    behind = front - d
    a = math.exp(-behind / 8.0) * smoothstep((front + 1.5 - d) / 2.0) * (1 - smoothstep((t - 8) / 7.0))
    return a * math.sin(2 * math.pi * behind / 7.0 + 0.6)


def pond(f, scene, gold_cells, house, p, L):
    src = mirrored(scene, gold_cells, house, L)
    cells = [(x, y) for y in range(L['water'], N) for x in range(N)]
    t = p - LAND
    sway = 1.5 * smoothstep(t / 3.0) * (1 - smoothstep((t - 5) / 11.0)) if t > 0 else 0.0
    rows = pk.reflection(2, src, L['water'], cells, lambda x, y: pk.stops_colour(POND, y - L['water']), strength=0.92,
                         squash=L['squash'], fade=lambda j: 1 - 0.30 * j / (N - L['water']), amp=sway, wavelength=8.0,
                         cycles=-2 * p / 13.0,
                         fallback=lambda x, y: src.get((max(0, min(N - 1, x)), y)))[1]
    for (x, y), c in rows.items():
        r = ring_at(x, y, p, L)
        c = mix(c, '#A8BCBC', 0.46 * r) if r > 0 else mix(c, '#0A2020', -0.46 * r)
        if y == L['water']:
            c = mix(c, '#0A1C1E', 0.55)
        f[(x, y)] = c


# ---- the heron

HERON_C = {'N': '#C6CCE0', 'k': '#303A6C', 'G': '#8494BC', 'g': '#4C5888', 'b': '#E2D69C', 'l': '#8C8478'}
# each pose is nine rows down to the belly; LEGS gives its last two rows and the folded leg against the belly
HERONS = {
    'rest': ["..........",
             "....NN....",
             "..kkkNbbb.",
             ".k..N.....",
             "...N......",
             "...NN.....",
             ".GG..NN...",
             "GGGGGGN...",
             "gggGGG...."],
    'up': [".......bb.",
           "....NNb...",
           "..kkkN....",
           ".k...N....",
           ".....N....",
           ".....N....",
           ".GG..NN...",
           "GGGGGGN...",
           "gggGGG...."],
    'back': ["..........",
             "....NN....",
             ".bbbNkkk..",
             ".....N..k.",
             "......N...",
             ".....NN...",
             ".GG..NN...",
             "GGGGGGN...",
             "gggGGG...."],
    'shake': ["..........",
              "....NN....",
              "..kkkNbbb.",
              ".k..N.....",
              "...N......",
              "g..NN..g..",
              ".GGG.NNg..",
              "GGGGGGNG..",
              "ggGGGGg..."],
    'shake2': ["..........",
               "....NN....",
               ".bbbNkkk..",
               ".....N..k.",
               "......N...",
               ".g...NN.g.",
               "gGGG.NNG..",
               "GGGGGGNg..",
               ".ggGGGg..."]}
# the leg it stands on, then the folded one: a knee before the belly and a foot drawn up
LEGS = {'left': [(3, 9), (3, 10), (6, 8), (5, 9)], 'both': [(3, 9), (3, 10), (5, 9), (5, 10)],
        'right': [(5, 9), (5, 10), (3, 9), (2, 9)]}
STORY = [(0, 'rest', 'left'), (9, 'up', 'left'), (13, 'back', 'left'), (16, 'shake', 'left'), (17, 'shake2', 'left'), (18, 'rest', 'left'),
         (19, 'shake', 'left'), (20, 'shake2', 'left'), (21, 'rest', 'left'), (22, 'rest', 'both'), (23, 'rest', 'right'),
         (29, 'rest', 'both'), (30, 'rest', 'left')]
CAP = {'rest': [(4, 1), (5, 1)], 'up': [(4, 1), (5, 1)], 'back': [(4, 1), (5, 1)], 'shake': [(4, 1)], 'shake2': []}
BACK = [(0, 7), (1, 6), (2, 6)]


def heron(f, p, L):
    x0, y0 = L['heron']
    _, what, leg = [s for s in STORY if s[0] <= p][-1]
    pk.sprite(f, x0, y0, HERONS[what], HERON_C)
    for i, j in LEGS[leg]:
        f[(x0 + i, y0 + j)] = HERON_C['l']
    cover = 1.0 if p < 17 else 0.0 if p < 23 else smoothstep((p - 22) / 9.0)
    for i, j in (CAP[what] + BACK if p != 16 else BACK[:2]):
        q = (x0 + i, y0 + j)
        f[q] = mix(f[q], '#FFFCF6', cover)
    for start, way in ((16, 1), (19, -1)):                          # crumbs thrown clear
        d = p - start
        if 0 <= d < 4:
            for i, (vx, vy) in enumerate([(-1.3, -0.8), (1.2, -1.0), (-0.7, -1.3)][:3 if way > 0 else 2]):
                q = (int(round(x0 + 3 + vx * (d + 1.6))), int(round(y0 + 5 + vy * (d + 1.4) + 0.55 * d * d)))
                if q in f:
                    f[q] = mix(f[q], '#FFFCF6', [0.9, 0.8, 0.55, 0.3][d])


# ---- falling snow

# the larger flakes: small uneven blobs, never a shape with four arms
FLAKES = [["aa", "a."], ["aa"], [".a", "aa"], ["aa", ".a"]]


def flakes(art, L):
    """The lines the flakes run down: (column, spacing, phase, depth, how far down they last)."""
    out = []
    for i in range(15):
        near = i % 3 == 0
        x = (i * 4.27 + 2.1 + 1.6 * noise(i, 1, 71)) % N
        out.append((x, 17.0 if near else 11.0, noise(i, 2, 71), near, L['water'] + (6 + 14 * noise(i, 3, 71) if near else 2 + 3 * noise(i, 3, 71))))
    return out


def snowfall(f, p, art, L):
    for i, (x0, gap, ph, near, end) in enumerate(flakes(art, L)):
        for j in range(-1, 7):
            y = (j + ph + p / POSES) * gap
            if not -1 <= y < end + 1:
                continue
            x = x0 + 1.3 * math.sin(y / 7.0 + x0)
            a = (0.95 if near else 0.62) * min(1.0, max(0.0, (end - y) / 4.0))
            if not art and 7 < x < 57:
                a *= smoothstep((y - 29) / 6.0)
            if a <= 0.02:
                continue
            rows = FLAKES[(i // 3 + j) % len(FLAKES)] if near else ["a"]
            cover = pk.part_cover(rows, {'a': '#FFFDF8' if near else '#F6F2F8'}, math.floor(x), y)
            pk.lay_part(f, cover, a, keep=lambda u, v: art or not near_calm(u, v))


# ---- one frame

def backdrop(L, art):
    f = {(x, y): pk.stops_colour(SKY, y) for y in range(N) for x in range(N)}
    hill(f, L)
    bank(f, L)
    for tree in L['pines']:
        pine(f, *tree)
    return {q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}


ROCKS = {True: [[(7.0, 57, 5.2, 4.6)], [(56.5, 60, 4.6, 4.6)]],
         False: [[(8.0, 66, 6.6, 4.6)], [(58.5, 62, 4.2, 4.4)]]}


def paint_frame(p, art, still):
    L = ART if art else FACE
    f = dict(still)
    before = dict(f)
    pavilion(f, L, p, art)
    gold_cells, house = set(), set()
    for (x, y), c in f.items():
        if before.get((x, y)) != c:
            house.add((x, y))
            r, g, b = pk.rgb(c)
            if r - b > 50:
                gold_cells.add((x, y))
    cushion(f, L, p)
    puff(f, L, p)
    pond(f, f, gold_cells, house, p, L)
    for lumps in ROCKS[art]:
        boulder(f, lumps)
    heron(f, p, L)
    snowfall(f, p, art, L)
    return {q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}


def compose(art):
    still = backdrop(ART if art else FACE, art)
    poses = [paint_frame(p, art, still) for p in range(POSES)]
    return [poses[pose(k)] for k in range(FRAMES)]


def paint(v):
    pk.press(v, compose(v.art), 'story')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, skies={'snow light': SKY},
                                 keep=[pk.stops_colour(SKY, y) for y in range(40)] +
                                 [mix('#868AA8', '#FBF6F2', t / 6.0) for t in range(1, 6)])
    pk.finish(problems, code)
