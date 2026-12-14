"""waimea-canyon: Waimea Canyon, a design of the Hawaii series.

The picture. Late afternoon on Kauaʻi, just after a shower, from the canyon's western rim. We look down and across
a deep, wide canyon. Its far wall runs right across the panel under a level green rim: rust-red, orange and maroon
cliffs in level lava layers that carry across every face, cut by gullies into spurs of uneven width and height, some
merging, with bright green in irregular patches on the crests' tops and broken ledges and dark forest pooled in the
gullies. A middle spur reaches in from the right and another from the left, and the canyon's floor lies
far below between them, dark green, with a thin silver stream winding down it. The low gold sun, behind us and to
the left, lights the far wall and the right-hand spurs warm orange and gold; the near wall on the left stands in
blue-violet shade with only its crest catching the light, and its shadow lies across the foot of the far wall. A
thin white waterfall threads down the far wall. The air is washed clean: a soft blue sky warming to gold at the
rim, a few cream trade-wind clouds with gold undersides, a soft cloud drifting in the canyon, and a full rainbow
arching right across the canyon from wall to wall, red outermost, soft, and faint where it crosses the bright wall.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the rainbow at its brightest and a white-tailed tropicbird,
small and far out in the canyon, gliding right, its two thin streamers trailing. It glides on along a long, flat
line, now and then lifting its wings into a soft V, banks at the right end, turns and glides back left a few rows
higher, banks again at the left end and comes round to where it began. A small cloud gathers at the left, drifts along the canyon, its shadow sliding across the red wall, and thins away
before it reaches the waterfall. Midway
through, the light softens from left to right as the sun dims behind thin cloud, and the rainbow fades with it, then
strengthens again as the light returns. The waterfall's thread shimmers slowly down.

How it is drawn. Each wall is a silhouette (`crest`) with spurs running down it (`spurs`, `tents`): tents of
uneven width and height that stand out of the wall, lean and broaden as they fall and merge where they meet. The face
of each turned to the sun is lit, the other shaded, and the wall set back between them forms the gullies. Over that
lie the canyon's lava layers (`stratum`): level bands of red, maroon and ochre earth of uneven depth that bend a
little over each spur, and the green: patches on the far wall's crests and ledges, forest in its gullies and toward
every wall's foot. The land is painted once as ramp steps; the light, the cloud's shadow and the cast shadow take
steps off it. The rainbow is a soft band of hue laid
over everything with a strength that falls on bright ground. The tropicbird (`bird`) is one of three hand-drawn
sprites seen from slightly below and the side (wings level in a shallow M, tilted in a bank, raised in a soft V),
mirrored for flying left and never rotated; its streamers are two 1 px lines trailing nearly level behind it,
parting toward their ends and sagging gently.

The face. The clock and the date sit on the still sky. The canyon's far rim lies at row 29, the rainbow arcs over
the canyon below it, and the near walls rise only in the side columns; the bird, the cloud and the light all move
below row 28.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'waimea-canyon'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Waimea Canyon", "category": "nature",
        "description": "A rainbow arches across the red and green walls of Waimea Canyon on Kauaʻi after a shower, "
                       "as a white-tailed tropicbird glides through. #kauai #hawaii #pixelart"}

pk.register_ramps({
    # rust-red canyon earth: violet-maroon shadow, rust, orange, apricot and gold where the low sun strikes
    'hi_waimea_earth': pk.make_ramp(['#1C1030', '#43183A', '#77233A', '#A8362E', '#CF552E', '#EA7C3C', '#F8A85A',
                                     '#FFD08A', '#FFEAC0'], 13),
    # the darker maroon layers
    'hi_waimea_maroon': pk.make_ramp(['#170C2C', '#341338', '#561C3E', '#7A2840', '#9C3A44', '#C05A50', '#DE8664',
                                      '#F4B488', '#FFDCB4'], 13),
    # the ochre layers
    'hi_waimea_ochre': pk.make_ramp(['#211430', '#4A2436', '#7A3E34', '#A65E34', '#CC843C', '#E8A84A', '#F8C866',
                                     '#FFE098', '#FFF2CC'], 13),
    # the green velvet on crests, ledges and the forest: blue-green shade, moss, bright yellow-green, gold-lit
    'hi_waimea_green': pk.make_ramp(['#081A2E', '#0C3040', '#124A42', '#1E6A3A', '#3E8A30', '#74A82C', '#AEC038',
                                     '#E0D060', '#FFE6A0'], 13),
})

# washed blue above, through a faint rose, to warm pale gold at the canyon's rim
SKY_ART = [(0, '#5E98DC'), (7, '#76AADE'), (13, '#98BCDC'), (18, '#C2C8D2'), (22, '#E8D2BC'), (26, '#F8D8AE'),
           (63, '#F8D8AE')]
SKY_FACE = [(0, '#6AA0DC'), (8, '#82B0DE'), (16, '#A0C0DC'), (23, '#C6C8D0'), (27, '#E6D0BC'), (30, '#F6D6B0'),
            (63, '#F6D6B0')]
HAZE = '#A48CC0'                                                   # distance hazes the far wall toward dusk blue
SHADE = '#34307A'                                                  # the blue of the near wall's shade
GOLD = '#FFD88A'
# the rainbow, outside in
BOW = ['#FF4A3A', '#FF8E2E', '#FFE04A', '#62D25A', '#3C8CFF', '#7A5CE6']


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    points = sorted(points)
    xs = [p[0] for p in points]
    if x <= xs[0]:
        return points[0][1]
    if x >= xs[-1]:
        return points[-1][1]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return points[-1][1]


# ---- the layout of each version. Walls back to front: their crest line as (column, row) corners, the row of their
# foot, and the spurs that run down them: where they start along the crest, how far apart, which way they lean as they
# fall, how wide they start and spread, how sharp they stand out. Then haze, sun (0: in shade), the depth of the lava
# layers and how much they bend over a spur. Then the floor and stream, the cast shadow's line (column, row, slope),
# the waterfall, the rainbow (centre, outer radius, width), the clouds, the cloud in the canyon and the bird's path.

ART = dict(
    walls=[dict(name='far', crest=[(-4, 22), (5, 21.6), (13, 22.3), (21, 21.5), (29, 22.1), (37, 21.3), (45, 22.3),
                                   (53, 21.7), (67, 22.2)], foot=54, spurs=(-6, 70, 8.0), start=1.2, lean=0.0,
                w0=1.8, grow=0.7, steep=0.9, haze=0.14, sun=0.9, seed=21, layer=2.6, bend=0.35, cap=1.5,
                patchy=True, ledgy=0.24, ripple=0.3),
           dict(name='rspur', crest=[(70, 27), (64, 28), (58, 31), (53, 35), (48, 40), (44, 46), (41, 52), (39, 58)],
                foot=60, spurs=(40, 70, 7.0), start=1.0, lean=-0.45, w0=1.5, grow=0.5, steep=0.9, haze=0.12, sun=1.0,
                seed=23, layer=2.4, bend=0.8, cap=1.0, turn=0.6),
           dict(name='nleft', crest=[(-3, 13), (2, 15), (6, 19), (10, 26), (14, 34), (18, 43), (22, 52), (25, 60),
                                     (27, 68)], foot=70, spurs=(-6, 30, 10.0), start=1.0, lean=0.55, w0=1.8,
                grow=0.6, steep=0.9, haze=0.0, sun=0.0, seed=24, layer=4.0, bend=0.15, cap=1.0, fur=0.3, ripple=0.3, ledges=False, forest=0.86),
           dict(name='nright', crest=[(70, 36), (63, 38), (58, 42), (53, 48), (49, 55), (46, 62), (45, 70)],
                foot=70, spurs=(40, 72, 9.5), start=1.0, lean=-0.5, w0=2.0, grow=0.75, steep=0.9, haze=0.0,
                sun=1.0, seed=25, layer=2.8, bend=0.2, cap=1.0, fur=0.4, ripple=0.4, turn=0.9, lip=0.7, forest=0.8)],
    floor=(50, 64), stream=(34, 51, 1.6),
    cast=(0, 31, 1.2), fall=dict(x=50, top=26, bottom=36),
    bow=(35, 54, 45.0, 6.0), clouds=[(9, 6, 1.0, 1), (56, 4, 0.8, 2)], drift=dict(row=29, size=1.1, x0=-4, x1=40),
    path=dict(cx=27, cy=40, rx=14, ry=1.8), sky=SKY_ART)

FACE = dict(
    walls=[dict(name='far', crest=[(-4, 29.4), (5, 29.0), (13, 29.6), (21, 28.8), (29, 29.4), (37, 28.7),
                                   (45, 29.6), (53, 29.0), (67, 29.4)], foot=56, spurs=(-6, 70, 8.0), start=1.0,
                lean=0.0, w0=1.8, grow=0.75, steep=0.9, haze=0.14, sun=0.9, seed=21, layer=2.3, bend=0.35, cap=1.0,
                patchy=True, ledgy=0.24, ripple=0.3),
           dict(name='rspur', crest=[(70, 33), (64, 34), (59, 37), (54, 41), (50, 45), (46, 50), (42, 55), (40, 60)],
                foot=62, spurs=(40, 70, 7.0), start=1.0, lean=-0.45, w0=1.5, grow=0.5, steep=0.9, haze=0.12, sun=1.0,
                seed=23, layer=2.2, bend=0.8, cap=1.0, turn=0.6),
           dict(name='nleft', crest=[(-3, 9), (2, 11), (5, 15), (8, 21), (9.5, 27.5), (11, 33), (14, 41), (18, 50),
                                     (21, 58), (24, 66)], foot=70, spurs=(-6, 26, 9.0), start=1.0, lean=0.5, w0=1.8,
                grow=0.6, steep=0.9, haze=0.0, sun=0.0, seed=24, layer=3.6, bend=0.15, cap=1.0, fur=0.3, ripple=0.3, ledges=False, forest=0.86),
           dict(name='nright', crest=[(70, 15), (64, 17), (60, 20), (57, 24), (55, 28.5), (53, 36), (51, 44),
                                      (48, 52), (46, 60), (45, 70)], foot=70, spurs=(42, 72, 9.0), start=1.0,
                lean=-0.4, w0=2.0, grow=0.7, steep=0.9, haze=0.0, sun=1.0, seed=25, layer=2.6, bend=0.2, cap=1.0, fur=0.4, ripple=0.4, turn=0.9, lip=0.7, forest=0.8)],
    floor=(54, 64), stream=(33, 55, 1.4),
    cast=(0, 37, 1.2), fall=dict(x=48, top=39, bottom=46),
    bow=(32, 70.5, 42.0, 5.0), clouds=[(3, 9, 0.7, 1), (61, 6, 0.6, 2)], drift=dict(row=35, size=0.85, x0=-2, x1=38),
    path=dict(cx=30, cy=47, rx=12, ry=1.6, big=False), sky=SKY_FACE)


# ---- the walls

def crest_at(W, x):
    return interp(W['crest'], x)


def spurs(W):
    """The spurs of a wall: (column where it leaves the crest, its row there, its own seed), spaced unevenly."""
    if '_spurs' not in W:
        a, b, gap = W['spurs']
        out, x, i = [], a, 0
        vary = W.get('patchy', False)
        while x < b:
            sd = W['seed'] * 100 + i
            drop = 7.0 * noise(i, 4, W['seed']) ** 2 if vary else 0.0          # some spurs begin lower down
            wide = 0.45 + 1.2 * noise(i, 5, W['seed']) if vary else 1.0        # broad buttresses and thin ribs
            tall = 0.6 + 0.7 * noise(i, 6, W['seed']) if vary else 1.0         # how far each stands out
            out.append((x, crest_at(W, x) + W['start'] + drop, sd, wide, tall))
            x += gap * ((0.45 + 1.1 * noise(i, 2, W['seed'])) if vary else (0.65 + 0.7 * noise(i, 2, W['seed'])))
            i += 1
        W['_spurs'] = out
    return W['_spurs']


def tents(W, x, y):
    """The spurs at (x, y) as tents standing out of the wall: the highest one's (height, slope across, how near its
    crest line, which spur), or None in a gully between them. Each spur runs down from the crest, leaning and
    wandering, and broadens as it falls; its two faces meet in a sharp crest."""
    best = None
    for x0, y0, sd, wide, tall in spurs(W):
        if y < y0:
            continue
        dy = y - y0
        cx = x0 + W['lean'] * dy + 2.2 * (vnoise(dy * 0.18, 0, 1.0, sd) - 0.5) * min(1.0, dy / 8)
        w = (W['w0'] + W['grow'] * dy ** 0.9 * (0.6 + 0.8 * noise(sd, 3, 7))) * wide
        d = (x + 0.5 - cx) / w
        if abs(d) >= 1:
            continue
        h = W['steep'] * tall * w * (1 - abs(d)) * min(1.0, 0.4 + dy / 4)
        if best is None or h > best[0]:
            best = (h, -1.0 if d > 0 else 1.0, abs(d), sd)
    return best


def stratum(W, x, y, h):
    """The lava layer at (x, y), on ground standing h out of the wall: level layers seen from above dip where a spur
    stands out, so each layer bends into a V over every spur. Returns its number and kind."""
    yy = y - W['bend'] * h + 1.4 * (vnoise(x * 0.5, 3, 6.0, W['seed'] + 3) - 0.5)
    j = math.floor(yy / W['layer'])
    k = noise(j, 77, W['seed'])
    kind = 'ledge' if k < W.get('ledgy', 0.16) else 'earth' if k < 0.6 else 'maroon' if k < 0.8 else 'ochre'
    return j, kind


def wall(land, W):
    """Paint one wall into land {(x, y): (ramp, step, haze, sun, name)}. On a spur the face turned to the low sun at
    the left is lit warm, the other in shade, and the crest between them catches the light; gullies are deep and
    green. Over that the lava layers in red, maroon and ochre, green ledges, green fur along each crest, a cap of
    forest on the rim and forest thickening toward the foot."""
    xs = [c[0] for c in W['crest']]
    for x in range(N):
        top = crest_at(W, x)
        if top >= W['foot'] or not min(xs) <= x <= max(xs):
            continue
        for y in range(max(0, int(math.ceil(top))), min(N, W['foot'] + 1)):
            depth = (y - top) / max(1.0, W['foot'] - top)
            sun = W['sun']
            t = tents(W, x, y)
            if t is None:
                h, face, near, sd = 0.0, 0.0, 1.0, 0
            else:
                h, face, near, sd = t
            lj, kind = stratum(W, x, y, h)
            ripple = W.get('ripple', 1.0) * math.sin(2 * math.pi * ((x + 0.5) / 2.7 + 0.6 * vnoise(x, y, 4.0, W['seed'] + 8)))
            gully = t is None or h < 0.6
            if gully:                                                 # the wall set back between spurs
                s = 4.0 + 0.5 * sun + (0.8 if W.get('patchy') else 0.0)
            elif face > 0:                                            # the face turned to the sun
                s = 6.4 + 1.6 * sun + 0.3 * ripple
                if near < 0.2:
                    s += (0.35 if W.get('patchy') else 0.8 + 0.5 * sun)   # the crest catches the light
            else:
                s = 4.2 + 0.4 * sun + 0.25 * ripple - 0.7 * (1 - near)
            s += W.get('turn', 0.0)                                   # the whole wall turned to the sun, or away
            s -= 1.2 * depth                                          # the light weakens down in the canyon
            fur = (not gully and noise(sd, 13, 5) < 0.6 and near < 0.08 + 0.14 * noise(sd, 11, 5)
                   and depth < W.get('fur', 0.5) * (0.3 + 0.7 * noise(sd, 12, 5)))
            ledge = kind == 'ledge' and not gully and face > 0 and W.get('ledges', True)
            low = depth > W.get('forest', 0.7) + 0.2 * vnoise(x, y, 5.0, W['seed'] + 9)
            dark = gully and depth > 0.35 + 0.3 * vnoise(x, y, 3.0, W['seed'] + 13)
            capped = y - top < W['cap']
            if W.get('patchy'):
                # green in irregular patches: on the crests' tops, on broken ledges, dark forest pooled in gullies
                blot = vnoise(x * 0.8, y * 0.8, 2.6, W['seed'] + 19)
                fur = not gully and near < 0.45 and depth < 0.22 and blot > 0.5
                ledge = kind == 'ledge' and vnoise(x * 0.6, y * 1.6, 3.0, W['seed'] + 23) > 0.42
                dark = gully and depth > 0.3 + 0.3 * vnoise(x, y, 3.0, W['seed'] + 13)
            if fur or ledge or low or capped or dark:
                ramp = 'hi_waimea_green'
                s -= 0.3
                if low or dark:
                    s += 1.4 * (vnoise(x, y, 2.2, W['seed'] + 17) - 0.5)     # a canopy, not a lawn
            else:
                ramp = {'earth': 'hi_waimea_earth', 'maroon': 'hi_waimea_maroon',
                        'ochre': 'hi_waimea_ochre'}.get(kind, 'hi_waimea_earth')
                if stratum(W, x, y + 1, h)[0] != lj:
                    s -= W.get('lip', 1.0)                            # each layer's foot darker under its lip
                if W.get('patchy') and face < 0 and not gully:
                    s = max(s + 0.5, 3.0)                             # shaded faces stay clear red, never mud
                    if ramp == 'hi_waimea_ochre':
                        ramp = 'hi_waimea_maroon'
            land[(x, y)] = (ramp, s, W['haze'], sun, W['name'])


def floor(land, L):
    """The canyon's floor, far below: dark green forest from the spurs' feet to the bottom of the panel."""
    y0, y1 = L['floor']
    for y in range(y0, N):
        for x in range(N):
            if (x, y) not in land or land[(x, y)][4] == 'far':
                s = 3.4 + 1.6 * vnoise(x, y, 2.2, 31) - 0.05 * (y - y0)
                land[(x, y)] = ('hi_waimea_green', s, 0.14, 0.6, 'floor')


def build_land(L, art):
    land = {}
    Ws = L['walls']
    wall(land, Ws[0])
    floor(land, L)
    for W in Ws[1:]:
        wall(land, W)
    if not art:                                                     # nothing but sky behind the clock
        land = {p: v for p, v in land.items() if not (10 <= p[0] <= 54 and p[1] <= 27)}
    return land


def stream(L, land):
    """The thin silver stream far below: one continuous line winding down the floor between the spurs' feet."""
    out = {}
    x0, y0, amp = L['stream']
    prev = None
    for y in range(y0, N):
        x = int(round(x0 + amp * math.sin((y - y0) * 0.42) - 0.12 * (y - y0)))
        if prev is not None and abs(x - prev) > 1:                  # keep the line joined
            for xx in range(min(x, prev) + 1, max(x, prev)):
                out[(xx, y)] = '#9AB0D6'
        if (x, y) in land and land[(x, y)][4] == 'floor':
            out[(x, y)] = mix('#8EA6D0', '#D8E4F2', 0.35 + 0.5 * vnoise(0, y, 2.0, 42))
        prev = x
    return {q: c for q, c in out.items() if q in land and land[q][4] == 'floor'}


def cast_shadow(L, x, y):
    """How deep the near left wall's shadow lies on the farther land at (x, y): a soft line slanting down-right."""
    x0, y0, slope = L['cast']
    return smoothstep((y - (y0 + slope * (x - x0))) / 3.0)


def land_colour(v, light=1.0, shadow=0.0, cast=0.0):
    """A land pixel's colour: its step, less where the light is dimmed or a shadow lies, the shade's blue, the haze."""
    ramp, s, haze, sun, name = v
    cast = cast if name in ('far', 'lspur', 'floor') else 0.0
    sun = sun * (1 - 0.7 * cast)
    s = s - 1.6 * shadow - 1.4 * (1 - light) * sun - 1.6 * cast
    if sun < 0.3:
        s -= 1.0 * (0.3 - sun) / 0.3
    s = round(s * 2) / 2
    c = shade(ramp, s)
    shd = max(0.0, 0.5 - sun) * 0.7 + 0.2 * shadow
    if shd > 0:
        c = mix(c, SHADE, shd)
    return mix(c, HAZE, haze)


# ---- sky and clouds

BILLOWS = [(-6, 2.0), (-3, 3.0), (0.5, 3.8), (4, 2.8), (7, 1.7)]


def sky_colour(L, x, y):
    return pk.stops_colour(L['sky'], y)


def cloud_cover(cx, cy, size, x, y):
    """A small trade-wind cloud's cover at (x, y): billows on a flat foot."""
    c = (x - cx) / size
    high = 0.0
    for bx, r in BILLOWS:
        d = (c - bx) / r
        if abs(d) < 1:
            high = max(high, r * size * math.sqrt(1 - d * d) * 0.85)
    up = cy + 0.5 - y
    if up < -0.5 or high <= 0:
        return 0.0
    return smoothstep((high - up + 0.5) / 1.2) * smoothstep((up + 0.9) / 1.2)


def cloud_colour(up):
    """Gold on the underside, lilac in the shade above it, cream on the lit tops."""
    if up < 1.6:
        return mix('#F4C682', '#C8B0C4', smoothstep(up - 0.4))
    return mix('#C8B0C4', '#FFF4DE', smoothstep((up - 1.6) / 1.8))


def drift_x(L, t):
    """Where the drifting cloud's middle is at time t: it gathers at the left, drifts right along the canyon and
    thins away before it reaches the waterfall, once a loop."""
    D = L['drift']
    return D['x0'] + (D['x1'] - D['x0']) * t


def drift_env(P):
    """How much of the cloud there is at pose P: none at the loop's ends, so the loop joins."""
    return pk.hold(P, POSES, (2, 9), (21, 29))


def drift_cover(L, x, y, t, dx=0, dy=0):
    """The soft cloud drifting in the canyon: a long, uneven bank of mist, thickest in a few lumps along its top,
    thinning to nothing at its ends and its foot. Its lumps travel with it."""
    D = L['drift']
    cx = drift_x(L, t)
    a = 0.0
    for off in (0,):
        c = (x + 0.5 - (cx - off + dx)) / D['size']
        if abs(c) > 14:
            continue
        r = y + 0.5 - (D['row'] + dy)
        top = -2.2 - 1.6 * math.exp(-((c + 2.5) / 3.2) ** 2) - 0.9 * math.exp(-((c - 4.0) / 2.4) ** 2)
        body = math.exp(-(c / 9.0) ** 4)
        inside = smoothstep((r - top) / 1.1) * (1 - smoothstep((r - 1.2) / 2.0))
        lump = 0.75 + 0.5 * vnoise(c * 1.4 + 40, r * 1.6, 3.0, 61)
        a = max(a, smoothstep((body * inside * lump - 0.18) / 0.5))
    return a


def drift_shadow(L, land, x, y, t):
    """The cloud's shadow on the far wall: the cloud's own shape, moved down and right, softened."""
    acc = 0.0
    for ox in (-1, 0, 1):
        for oy in (-1, 0, 1):
            acc += drift_cover(L, x + ox, y + oy, t, dx=7, dy=6)
    return 0.8 * acc / 9


# ---- the rainbow

def bow_alpha(L, x, y, art):
    """The rainbow at (x, y): (where across the band 0 outer .. 1 inner, strength), or None. Soft at both edges."""
    cx, cy, R, w = L['bow']
    d = math.hypot(x + 0.5 - cx, (y + 0.5 - cy))
    u = (R - d) / w
    if u < -0.25 or u > 1.25:
        return None
    if not art and 10 <= x <= 54 and y <= 27:
        return None
    edge = smoothstep((u + 0.25) / 0.5) * smoothstep((1.25 - u) / 0.5)
    return max(0.0, min(1.0, u)), edge


def bow_colour(u):
    i = u * (len(BOW) - 1)
    j = min(len(BOW) - 2, int(i))
    return mix(BOW[j], BOW[j + 1], i - j)


def luma(c):
    r, g, b = pk.rgb(c)
    return (0.299 * r + 0.587 * g + 0.114 * b) / 255.0


def lay_bow(f, L, art, strength):
    """Lay the rainbow over what is there: strongest on dark ground, faint on the bright wall and the pale sky."""
    if strength <= 0:
        return
    for y in range(N):
        for x in range(N):
            b = bow_alpha(L, x, y, art)
            if b is None:
                continue
            u, edge = b
            under = f[(x, y)]
            lu = luma(under)
            a = strength * edge * (0.6 - 0.3 * smoothstep((lu - 0.35) / 0.45))
            a = round(a * 10) / 10
            if a > 0:
                f[(x, y)] = mix(under, bow_colour(u), a)


# ---- the waterfall

def waterfall(f, L, t):
    """A thin white thread down the far wall, shimmering slowly downward, lost for a pixel behind two ledges, with a
    little mist where it lands."""
    W = L['fall']
    gaps = {W['top'] + 8}
    for y in range(W['top'], W['bottom'] + 1):
        if y in gaps:
            continue
        x = W['x'] + (1 if y > W['top'] + 6 else 0)
        sh = 0.5 + 0.5 * math.cos(2 * math.pi * (y / 6.0 - 4 * t))
        f[(x, y)] = mix(f[(x, y)], mix('#C4CCE2', '#FFF8EE', sh), 0.85)
    yb, xb = W['bottom'], W['x'] + 1
    for q in ((xb - 1, yb + 1), (xb, yb + 1), (xb + 1, yb + 1)):
        f[q] = mix(f[q], '#E0E8F2', 0.45)


# ---- the tropicbird

def path(L, P):
    """The bird's place at pose P (fractional) on a long, flat, slow loop across the canyon: right along a lower line,
    a turn at the right end, left along a line a few rows higher, a turn at the left end. Returns (x, y, phase)."""
    O = L['path']
    ph = 2 * math.pi * P / POSES
    return O['cx'] + O['rx'] * math.sin(ph), O['cy'] + O['ry'] * math.cos(ph), ph


# Three fixed poses of a small tropicbird seen from slightly below and the side, flying right: wings level in a
# shallow M, wings tilted as it banks, wings raised in a soft V. White, a black bar at each wingtip, a 2 px white
# body hanging under the wings and a yellow-orange bill at its front. Mirrored for flying left; never rotated.
SPRITES = {
    True: {'level': [".KWW.WWK.",
                     "K...W...K",
                     "....WWY.."],
           'bank': [".KWW.....",
                    "K...W.WK.",
                    "....WWY.K"],
           'raised': ["K.......K",
                      ".KW...WK.",
                      "...W.W...",
                      "....WWY.."]},
    False: {'level': [".KW.WK.",
                      "K..W..K",
                      "...WWY."],
            'bank': ["KKW....",
                     "...W.WK",
                     "...WWY."],
            'raised': ["K.....K",
                       ".W...W.",
                       "..W.W..",
                       "...WWY."]}}
BIRD_COL = {'W': '#FFFFFF', 'K': '#1C1A30', 'Y': '#FFA830', 'S': '#EEF0FA'}
RAISED = {2, 3, 4, 18, 19, 20}                                       # poses gliding with wings in a soft V


def bird(L, P):
    """The tropicbird at pose P: {(x, y): colour}. It flies right along the lower line and left along the upper one,
    in level glide with now and then its wings raised, and banks for a few poses at each end before it turns. Its two
    streamers, a pixel wide, trail level behind the body, part by a pixel toward their ends and sag gently; in a turn
    they lean up to 2 px toward it."""
    x, y, ph = path(L, P)
    x, y = int(round(x)), int(round(y))
    big = L['path'].get('big', True)
    right = math.cos(ph) > 0
    turning = abs(math.cos(ph)) < 0.4
    kind = 'bank' if turning else 'raised' if int(round(P)) % POSES in RAISED else 'level'
    rows = SPRITES[big][kind]
    if not right:
        rows = [r[::-1] for r in rows]
    # the bill sits at (x + 1, y) when flying right, (x - 1, y) when flying left
    by, bx = next((r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == 'Y')
    ax, ay = x + (1 if right else -1) - bx, y - by
    out = {}
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch != '.':
                out[(ax + c, ay + r)] = BIRD_COL[ch]
    # the streamers, from just behind the body's tail
    back = -1 if right else 1
    tx = x + back * 2
    length = 8 if big else 6
    # in a turn, toward the line it is turning onto: up at the right end, down at the left end
    lean = 0.0
    if turning:
        lean = -1.3 if math.sin(ph) > 0 else 1.3
        lean *= 1 - abs(math.cos(ph)) / 0.4
    for d in range(length):
        u = d / max(1, length - 1)
        sag = 0.2 * d + 0.9 * u * u
        yy = y + sag + lean * u * u
        q = (tx + back * d, int(round(yy)))
        if q not in out:
            out[q] = BIRD_COL['S']
        if u > 0.45:                                                  # the second streamer parts below the first
            q2 = (tx + back * d, int(round(yy)) + 1 + (1 if u > 0.8 else 0))
            if q2 not in out:
                out[q2] = BIRD_COL['S']
    return out


# ---- composing

_CACHE = {}


def setup(art):
    if art not in _CACHE:
        L = ART if art else FACE
        land = build_land(L, art)
        _CACHE[art] = (L, land, stream(L, land))
    return _CACHE[art]


def light_at(x, P):
    """How bright the sun is on column x at pose P: once a loop it dims behind thin cloud, from left to right."""
    return 1.0 - 0.55 * pk.bump((P - 7) / POSES - x / 260.0, 0.5)


def bow_strength(P):
    """The rainbow fades as the light dims and comes back with it; at its brightest at frame 0."""
    return round((1.0 - 0.8 * pk.bump((P - 8) / POSES, 0.55)) * 8) / 8


def frame(k, art):
    P = pose(k)
    t = P / POSES
    L, land, water = setup(art)
    f = {}
    for y in range(N):
        for x in range(N):
            f[(x, y)] = sky_colour(L, x, y)
    for cx, cy, size, _ in L['clouds']:
        for y in range(N):
            for x in range(N):
                a = cloud_cover(cx, cy, size, x, y)
                if a > 0.05 and (x, y) not in land:
                    f[(x, y)] = mix(f[(x, y)], cloud_colour(cy + 0.5 - y), round(min(1, a) * 4) / 4)
    for p, v in land.items():
        sh = drift_shadow(L, land, p[0], p[1], t) * drift_env(P) if v[4] in ('far', 'lspur', 'rspur') else 0.0
        sh = round(sh * 4) / 4
        lt = round(light_at(p[0], P) * 8) / 8
        f[p] = land_colour(v, lt, sh, cast_shadow(L, *p))
    # the near left wall's crest catches the low sun
    for p, v in land.items():
        if v[4] == 'nleft' and (p[0], p[1] - 1) not in land:
            f[p] = mix(f[p], '#FFB27A', 0.55)
    for p, c in water.items():
        f[p] = c
    waterfall(f, L, t)
    for y in range(N):
        for x in range(N):
            a = drift_cover(L, x, y, t) * drift_env(P)
            if a > 0.05:
                if not art and 9 <= x <= 55 and y <= 28:
                    continue
                up = L['drift']['row'] + 0.5 - y
                col = mix('#F6C48C', '#FFF0DA', smoothstep((up + 0.5) / 2.5))
                f[(x, y)] = mix(f[(x, y)], col, round(min(1, a * 0.85) * 4) / 4)
    lay_bow(f, L, art, bow_strength(P))
    for q, c in bird(L, P).items():
        if 0 <= q[0] < N and 0 <= q[1] < N:
            f[q] = c
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'canyon')


KEYS = [0, 6, 12, 18, 24, 30, 36, 42]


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


KEEP = ([pk.stops_colour(SKY_FACE, y) for y in range(30)] + [pk.stops_colour(SKY_ART, y) for y in range(24)])

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS[:4]
        sheet = Image.new('RGB', (len(ks) * 520 + len(ks) * 140, 520 * 2), (30, 30, 30))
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
    _, problems, code = pk.build(SLUG, paint, META, skies={'washed afternoon': SKY_FACE}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
