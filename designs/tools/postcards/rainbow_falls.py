"""rainbow-falls: Rainbow Falls, a design of the Hawaii series.

The picture. Morning at Rainbow Falls in Hilo, on the Big Island. A broad white curtain of water, about a third of
the panel wide, pours over the overhanging lip of a wide black lava ledge and drops into a round, deep green pool.
Behind and beneath the curtain the lava is hollowed into a dark cave, deeper on the left. Billows of white spray rise
from the fall's foot, and the low morning sun, behind the viewer, throws a small soft rainbow into the spray, low
across the foot, red outermost. Rainforest frames it all: banyan trunks at both sides with a few aerial roots of
unlike length hanging from their limbs, a lit band of forest along the top of the cliff, monstera and fern leaves and
orange-red ginger in the near corners, and a small bright gold morning sky above the canopy. High in the side
columns, branches of ʻōhiʻa carry red pompom blossoms.

The loop, 48 frames at 200 ms (9.6 s), told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the fall pouring, the rainbow glowing in the spray and an
ʻapapane, a small crimson honeycreeper with black wings and a curved black bill, perched by a blossom on the left
branch. The water's texture streams down the curtain in broad, slow bands, a band every 8 rows moving a row a pose,
so each pixel brightens and dims every 2.4 s; the spray billows rise and swell twice a loop; rings spread across the
pool from the foot. A puff of breeze lifts the spray higher (poses 7-12) and the rainbow brightens in it, then the
spray settles and the rainbow fades a little below where it began (poses 16-30) and comes back. The perched ʻapapane
hops to the next blossom and back; a second one flits in from the left, across the scene, and lands on the right
branch, rests, and flies off to the right before the loop joins.

How it is drawn. The still picture is materials (ramp, step) per pixel, back to front; each frame resolves them
with what moves: the curtain (`fall_colour`), the spray (`spray`), the pool's rings (`pool_step`), the rainbow
(`lay_bow`, its strength falling on bright ground) and the birds, three fixed hand-drawn sprites (perched, wings up,
wings level) mirrored for direction and never rotated.

The face. The clock and the date sit on the still morning sky in the series' dark pair (ink navy, deep plum). The
forest along the cliff top lies at rows 22-30 and the fall, the spray, the pool and the rainbow below it; the trees
and both birds' branches stand in the side columns, and the flying bird crosses only below row 28.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'rainbow-falls'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Rainbow Falls", "category": "nature",
        "description": "Rainbow Falls in Hilo pours a broad white curtain over black lava into its green pool, a "
                       "rainbow glowing in the morning spray, as ʻapapane flit in the trees. #hilo #hawaii #pixelart"}

pk.register_ramps({
    # black lava, wet: violet-black to a warm grey where the morning sun catches it
    'hi_rf_lava': pk.make_ramp(['#0C0A16', '#18142A', '#262036', '#3A3244', '#544A56', '#7C6E6C', '#B09C86',
                                '#E0CAA4'], 13),
    # rainforest leaves: blue-green shade, moss, yellow-green, gold where the low sun strikes
    'hi_rf_leaf': pk.make_ramp(['#061A1C', '#0A2C26', '#12442C', '#22642E', '#468A30', '#86AE36', '#CCCC5C',
                                '#FFE8A4'], 13),
    # the pool: deep bottle green to a glowing pale jade
    'hi_rf_pool': pk.make_ramp(['#031A1C', '#062C28', '#0B4236', '#165C42', '#2A7A50', '#5AA066', '#A6D0A0',
                                '#E6F6D8'], 13),
    # banyan bark: grey-brown, lilac in shade, warm where lit
    'hi_rf_bark': pk.make_ramp(['#16121E', '#2C2430', '#463A3E', '#665648', '#8E7A5E', '#BCA67C', '#E6D2A2']),
    # the falling water: lilac-grey in its shade, cream-white in the sun
    'hi_rf_water': pk.make_ramp(['#3C3E62', '#666C92', '#949EBE', '#C2CCDC', '#E6ECEC', '#FFFCF0']),
})

# a small bright morning sky: soft blue over cream over gold at the canopy
SKY_ART = [(0, '#8CB8E6'), (4, '#A8C8E6'), (8, '#D8D8D4'), (11, '#F6DCB0'), (63, '#F6DCB0')]
SKY_FACE = [(0, '#86B4E4'), (7, '#9EC2E6'), (14, '#BCD0E2'), (20, '#DCD8D2'), (25, '#F2DCB8'), (30, '#FADCAA'),
            (63, '#FADCAA')]
SPRAY = '#FFF8EC'
SPRAY_SHADE = '#C6CCE2'
CAVE = ['#07060E', '#0E0B18', '#171324']
# the rainbow, outside in
BOW = ['#FF4E3E', '#FF9432', '#FFE450', '#66D460', '#4A90FF', '#8060E8']


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    if x <= points[0][0]:
        return points[0][1]
    if x >= points[-1][0]:
        return points[-1][1]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return points[-1][1]


# ---- each version's layout. rim: the forest's top along the cliff (corners); lip: the ledge the water pours from;
# fall: the curtain's top and bottom rows and its edges at the lip; cave: its top over the middle and its ends;
# pool: its ellipse; bow: the rainbow's centre, outer radius and width; trees: the banyan trunks; roots: aerial roots
# (column, top, length); branches: the ʻōhiʻa branches (from, to) and their blossoms; perches for the birds.

ART = dict(sky=SKY_ART,
           rim=[(-2, 9), (8, 11), (16, 10), (24, 11), (32, 10), (40, 11), (48, 10), (56, 11), (66, 10)],
           edge=[(-2, 19), (10, 18), (18, 16), (46, 16), (54, 18), (66, 19)],
           lip=16,
           fall=dict(top=16, bottom=44, x0=21.5, x1=42.5, spread=1.6),
           cave=dict(top=22, l=14.0, r=47.0, cx=30.0, bottom=44),
           pool=dict(cx=32.0, cy=51.0, rx=27.0, ry=7.5),
           foot=43,
           spray=dict(h=8.0, hw=17.0, mist=9.0),
           bow=dict(cx=32.0, cy=62.5, R=21.0, w=5.0),
           trees=[dict(x=2.5, w=7.0, top=0, seed=1), dict(x=61.0, w=7.0, top=0, seed=2)],
           canopy=[(3, 2, 10, 6), (62, 1, 9, 6), (26, -1, 8, 3), (43, -1, 7, 3)],
           roots=[(6, 8, 24), (10, 7, 13), (55, 6, 11), (58, 7, 27)],
           branches=[((3, 16), (21, 7)), ((62, 15), (45, 8))],
           blossoms=[(9, 10), (23, 6), (44, 7), (57, 10)],
           perchA=[(12, 6), (16, 4)], perchB=(49, 6),
           pathB=[(-5, 27), (1, 25), (7, 26), (14, 24), (21, 22), (28, 20), (35, 17), (43, 12)],
           offB=[(53, 3), (58, 1), (63, -1)],
           bank=56)

FACE = dict(sky=SKY_FACE,
            rim=[(-2, 22), (6, 24), (10, 26), (20, 25), (32, 26), (44, 25), (54, 26), (58, 24), (66, 22)],
            edge=[(-2, 31), (10, 30), (18, 29), (46, 29), (54, 30), (66, 31)],
            lip=29,
            fall=dict(top=29, bottom=50, x0=22.5, x1=41.5, spread=1.3),
            cave=dict(top=33, l=16.0, r=46.0, cx=30.0, bottom=50),
            pool=dict(cx=32.0, cy=57.5, rx=27.0, ry=6.0),
            foot=50,
            spray=dict(h=6.5, hw=15.0, mist=7.0),
            bow=dict(cx=32.0, cy=68.0, R=18.5, w=4.2),
            trees=[dict(x=1.0, w=4.6, top=0, seed=1), dict(x=62.5, w=4.6, top=0, seed=2)],
            canopy=[(3, 2, 8, 6), (61, 2, 8, 6)],
            roots=[],
            branches=[((1, 25), (9, 20)), ((63, 25), (55, 21)), ((6, 22), (8, 15))],
            blossoms=[(8, 13), (1, 11), (61, 18)],
            perchA=[(2, 19), (5, 17)], perchB=(55, 18),
            pathB=[(-5, 36), (1, 34), (7, 36), (14, 33), (21, 35), (28, 32), (35, 34), (42, 31), (49, 32), (55, 28),
                   (56, 23)],
            offB=[(56, 13), (61, 10), (66, 8)],
            bank=61)


def L_of(art):
    return ART if art else FACE


# ---- the still picture as materials: {(x, y): ('ramp', step)} or '#colour'

def sky(L, x, y):
    return pk.stops_colour(L['sky'], y)


def forest_top(m, L, art):
    """The forest along the top of the cliff: lumpy crowns lit gold from the front-left, a shadow under each."""
    for x in range(N):
        top = interp(L['rim'], x) + 1.8 * (vnoise(x, 0, 2.2, 11) - 0.5)
        bot = interp(L['edge'], x)
        for y in range(max(0, int(math.ceil(top))), int(bot) + 1):
            lump = vnoise(x, y, 2.4, 12)
            hi = vnoise(x - 1, y - 1, 2.4, 12)
            s = 4.4 + 2.2 * lump + 3.0 * max(0.0, lump - hi) * 3 - 0.25 * (y - top)
            if y - top < 1.2:
                s += 1.2                                             # crowns' tops catch the sun
            m[(x, y)] = ('hi_rf_leaf', s)


def cave_top(L, x):
    C = L['cave']
    if x < C['l'] or x > C['r']:
        return None
    u = (x - C['cx']) / ((C['r'] - C['cx']) if x > C['cx'] else (C['cx'] - C['l']))
    return C['top'] + 7.0 * u ** 2 * (1.25 if x > C['cx'] else 0.8) + 1.2 * (vnoise(x, 2, 2.0, 13) - 0.5)


def cliff(m, L):
    """The black lava wall from the forest's edge down to the pool: blocky columnar faces lit warm on their left,
    darker where they turn away, wet and glossy beside the fall; the overhanging lip over the fall, its underside in
    shadow; and the cave behind the curtain."""
    P = L['pool']
    lip = L['lip']
    for x in range(N):
        e = interp(L['edge'], x)
        for y in range(int(math.ceil(e)), int(P['cy']) + 1):
            band = (y + int(5 * noise(x // 5, 1, 27))) // 4
            col = (x + int(4 * noise(band, 2, 28))) // 5
            face = noise(col, band, 22)
            s = 2.0 + 2.6 * face + 0.7 * (vnoise(x, y, 1.6, 29) - 0.5)
            if (x + int(4 * noise(band, 2, 28))) % 5 == 0:
                s += 1.6                                             # a lit edge on each block's left
            if (y + int(5 * noise(x // 5, 1, 27))) % 4 == 3:
                s -= 0.9                                             # shadow under each block
            s -= 0.04 * (y - e)
            m[(x, y)] = ('hi_rf_lava', s)
    # the lip: a heavy overhanging ledge, its top lit, its underside dark
    F = L['fall']
    for x in range(int(F['x0']) - 7, int(F['x1']) + 8):
        out = min(x - (F['x0'] - 7), F['x1'] + 7 - x)
        if out < 0:
            continue
        thick = 2 + (1 if noise(x // 3, 5, 31) < 0.5 else 0) + (1 if out > 3 and noise(x // 2, 6, 31) < 0.3 else 0)
        rise = 0 if out < 2 else int(2.4 * vnoise(x, 0, 2.2, 34))       # boulders along the lip, uneven
        for j in range(-1 - rise, thick + 1):
            y = lip + j
            if j < 0:
                m[(x, y)] = ('hi_rf_lava', 6.6 + 0.4 * (j == -1 - rise) * 2 + 0.6 * vnoise(x, y, 1.5, 32))
            elif j < thick:
                m[(x, y)] = ('hi_rf_lava', 4.4 - 1.3 * j + 0.8 * vnoise(x, j, 1.4, 33))
            else:
                m[(x, y)] = ('hi_rf_lava', 0.2)
    # the cave behind and beneath the curtain
    C = L['cave']
    for x in range(N):
        t = cave_top(L, x)
        if t is None:
            continue
        for y in range(int(math.ceil(t)), C['bottom'] + 2):
            d = y - t
            m[(x, y)] = ('cave', d)
    # ferns and moss hanging from the ledges in uneven tongues, away from the fall
    for x in range(N):
        if F['x0'] - 9 < x < F['x1'] + 9:
            continue
        e = interp(L['edge'], x)
        ln = int(5 * vnoise(x, 1, 1.7, 23) ** 1.3)
        for j in range(ln + 1):
            y = int(math.ceil(e)) + j
            m[(x, y)] = ('hi_rf_leaf', 5.4 - 0.8 * j + 1.4 * vnoise(x, y, 1.3, 24))
    for (lx, ly, w) in ledges(L):
        for x in range(lx, lx + w):
            ln = 1 + int(4 * noise(x, ly, 25) ** 1.5)
            for j in range(ln):
                m[(x, ly + j)] = ('hi_rf_leaf', 5.0 - 0.9 * j + 1.2 * vnoise(x, j, 1.2, 26))


def ledges(L):
    lip = L['lip']
    h = L['foot'] - lip
    return [(5, int(lip + 0.45 * h), 6), (52, int(lip + 0.3 * h), 7), (50, int(lip + 0.72 * h), 5),
            (8, int(lip + 0.8 * h), 4)]


def pool_cells(L):
    P = L['pool']
    out = []
    for y in range(int(P['cy'] - P['ry']) - 1, int(P['cy'] + P['ry']) + 2):
        for x in range(N):
            d = math.hypot((x + 0.5 - P['cx']) / P['rx'], (y + 0.5 - P['cy']) / P['ry'])
            if d <= 1.0:
                out.append((x, y))
    return out


def pool_rim(m, L):
    """Black boulders round the pool's near edge, lit on top."""
    P = L['pool']
    for x in range(N):
        dx = (x + 0.5 - P['cx']) / P['rx']
        if abs(dx) >= 1:
            yb = P['cy']
        else:
            yb = P['cy'] + P['ry'] * math.sqrt(1 - dx * dx)
        yb += 0.9 * (vnoise(x, 3, 2.5, 51) - 0.5)
        for y in range(int(yb), N):
            boulder = (x + int(3 * noise(y // 3, 1, 52))) // 4
            s = 3.0 + 2.0 * noise(boulder, y // 3, 53) - 0.4 * (y - yb) / 3
            if y - yb < 1.0:
                s += 2.2
            m[(x, y)] = ('hi_rf_lava', s)


def trunks(m, L):
    """Banyan trunks: a thick, knotted column of several fused stems, lit on the left, with deep grooves."""
    for T in L['trees']:
        for y in range(T['top'], N):
            w = T['w'] * (1.0 + 0.35 * smoothstep((y - 46) / 18))
            a = T['x'] - w / 2 + 0.6 * (vnoise(y, 0, 4.0, T['seed']) - 0.5)
            b = a + w
            for x in range(int(math.floor(a)), int(math.ceil(b))):
                if not 0 <= x < N:
                    continue
                u = (x + 0.5 - a) / w
                if u < 0 or u > 1:
                    continue
                # fused stems of unlike width: a groove where one meets the next, each rounded, lit on its left
                xr = x + 0.5 - a + 1.4 * (vnoise(y * 0.12, T['seed'], 1.0, 5) - 0.5) * 2
                edges = [0.0, 1.6 + 0.8 * noise(1, T['seed'], 6), 3.6 + 0.6 * noise(2, T['seed'], 6),
                         5.0 + 0.8 * noise(3, T['seed'], 6), 99.0]
                i = max(j for j in range(4) if xr >= edges[j]) if xr >= 0 else 0
                lo, hi = edges[i], min(edges[i + 1], w)
                v = (xr - lo) / max(0.8, hi - lo)
                s = 2.4 + 1.4 * math.cos(math.pi * (u - 0.25)) + 1.3 * (0.6 - v) + 0.3 * (vnoise(x, y * 0.4, 1.5, 7) - 0.5)
                if v < 0.18 and i > 0:
                    s -= 1.4                                          # the groove
                if vnoise(x * 0.8, y * 0.25, 2.0, T['seed'] + 8) > 0.74 and y > 6:
                    m[(x, y)] = ('hi_rf_leaf', 3.4 + 1.4 * vnoise(x, y, 1.3, 9))     # moss
                    continue
                m[(x, y)] = ('hi_rf_bark', s)


def roots(m, L):
    """Aerial roots: a few thin strands hanging from the limbs, each its own length, wandering a little and tapering;
    some doubled for a few rows, none evenly spaced."""
    for i, (x0, y0, ln) in enumerate(L['roots']):
        for j in range(ln):
            x = x0 + int(round(1.1 * (vnoise(j * 0.25, i, 1.0, 41) - 0.5) * 2))
            s = 3.2 + (0.8 if j % 5 < 2 else 0.0) - 0.6 * (j / ln)
            m[(x, y0 + j)] = ('hi_rf_bark', s)
            if j < ln * 0.4 and noise(i, 1, 42) < 0.5:
                m[(x + 1, y0 + j)] = ('hi_rf_bark', 1.8)
        tip = x0 + int(round(1.1 * (vnoise((ln - 1) * 0.25, i, 1.0, 41) - 0.5) * 2))
        m[(tip, y0 + ln)] = ('hi_rf_bark', 2.0)


def canopy(m, L, art):
    """Leaf masses overhanging the top corners, lit gold on their upper left."""
    for (cx, cy, rx, ry) in L['canopy']:
        for y in range(max(0, cy - ry - 2), cy + ry + 3):
            for x in range(max(0, cx - rx - 3), min(N, cx + rx + 4)):
                if not art and 10 <= x <= 54:
                    continue
                d = math.hypot((x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry)
                d += 0.5 * (vnoise(x, y, 2.0, 61) - 0.5)
                if d > 1.0:
                    continue
                lump = vnoise(x, y, 2.2, 62)
                hi = vnoise(x - 1, y - 1, 2.2, 62)
                s = 2.6 + 2.2 * lump + 3.0 * max(0.0, lump - hi) * 3 + 1.6 * (1 - d) * 0
                if d > 0.82:
                    s += 1.0
                m[(x, y)] = ('hi_rf_leaf', s)


def branches(m, L):
    """The ʻōhiʻa branches: a twisting grey limb with tufts of small grey-green leaves and red pompom blossoms."""
    for (x0, y0), (x1, y1) in L['branches']:
        pts = pk.line(x0, y0, x1, y1)
        for i, (x, y) in enumerate(pts):
            m[(x, y)] = ('hi_rf_bark', 4.0 + 0.6 * (i % 3 == 0))
            if i < len(pts) * 0.5:
                m[(x, y + 1)] = ('hi_rf_bark', 2.2)
        for i, (x, y) in enumerate(pts[2::3]):
            for dx, dy in ((0, -1), (1, -1), (-1, 1), (1, 1), (0, 2) if i % 2 else (2, 0)):
                q = (x + dx, y + dy)
                if q not in m or m[q][0] != 'hi_rf_bark':
                    m[q] = ('hi_rf_leaf', 4.6 + 1.6 * noise(*q, 64))
    for (bx, by) in L['blossoms']:
        for j, row in enumerate(['W.W.W', '.RrR.', 'rRWRr', '.rRr.', '..g..']):
            for i, ch in enumerate(row):
                q = (bx + i - 2, by + j - 2)
                if ch == 'g':
                    m[q] = ('hi_rf_leaf', 4.0)
                if ch == 'r':
                    m[q] = '#C8302C'
                elif ch == 'R':
                    m[q] = '#FF4A34'
                elif ch == 'W':
                    m[q] = '#FFB060'


def plants(m, L, art):
    """The near bank: monstera leaves in the left corner, fern fronds on the right, orange-red ginger torches."""
    y0 = L['bank']
    if art:
        leaves = [(6, 58, 7.0, 4.6, -0.5), (15, 61, 6.0, 4.0, 0.4)]
        fronds = [(63, 63, -1, 14, 0.9), (56, 63, -1, 10, 1.1), (48, 63, 1, 9, 0.8)]
        gingers = [(22, 63), (25, 62), (44, 63)]
    else:
        leaves = [(5, 61, 6.0, 3.6, -0.5)]
        fronds = [(63, 63, -1, 11, 0.9), (54, 63, 1, 8, 0.8)]
        gingers = [(12, 63), (51, 63)]
    for (cx, cy, rx, ry, tilt) in leaves:
        for y in range(int(cy - ry) - 2, int(cy + ry) + 3):
            for x in range(int(cx - rx) - 2, int(cx + rx) + 3):
                dx, dy = x + 0.5 - cx, y + 0.5 - cy
                ux = dx * math.cos(tilt) + dy * math.sin(tilt)
                uy = -dx * math.sin(tilt) + dy * math.cos(tilt)
                d = math.hypot(ux / rx, uy / ry)
                if d > 1:
                    continue
                ang = math.atan2(uy, ux)
                slit = d > 0.45 and (math.sin(ang * 5 + 0.6) > 0.82)
                if slit:
                    continue
                rib = abs(uy) < 0.6 and ux > -rx * 0.8
                s = 4.2 + 2.2 * (1 - d) + (0.8 if uy < 0 else -0.4) + (1.2 if rib else 0)
                m[(x, y)] = ('hi_rf_leaf', s)
    for (x0, yy, d, ln, curl) in fronds:
        # a curved rachis, and leaflets as short strokes swept toward the tip, every second step, with gaps
        def at(i):
            t = i / ln
            return x0 + d * i * 0.9, yy - ln * 0.55 * math.sin(math.pi * t * 0.8) * curl + 0.25 * i * t
        for i in range(ln):
            x, y = at(i)
            t = i / ln
            m[(int(round(x)), int(round(y)))] = ('hi_rf_leaf', 4.6 - 0.8 * t)
            if i % 2 or i == 0:
                continue
            leaf = 1.2 + 2.6 * math.sin(math.pi * min(1.0, t * 1.3 + 0.12))
            for side in (-1, 1):
                for r in range(1, int(round(leaf)) + 1):
                    q = (int(round(x + d * 0.55 * r)), int(round(y + side * 0.85 * r)))
                    if 0 <= q[0] < N and 0 <= q[1] < N:
                        m[q] = ('hi_rf_leaf', 6.4 - 0.5 * r - 1.2 * t + (0.8 if side < 0 else -0.6))
    for gx, gy in gingers:
        for j, row in enumerate(['.R..', 'RRr.', 'RRr.', 'rRr.', '.g.l', 'lg..']):
            for i, ch in enumerate(row):
                q = (gx + i - 1, gy - 5 + j)
                col = {'R': '#F0483A', 'r': '#A82634', 'g': ('hi_rf_leaf', 3.6), 'l': ('hi_rf_leaf', 5.6)}.get(ch)
                if col and 0 <= q[0] < N and 0 <= q[1] < N:
                    m[q] = col
    # undergrowth along the bank, under the plants
    for x in range(N):
        top = y0 + 2.5 * (vnoise(x, 5, 3.0, 85) - 0.5) - 2 * smoothstep((abs(x - 32) - 18) / 10)
        for y in range(int(top), N):
            if (x, y) not in m or m[(x, y)][0] == 'hi_rf_lava':
                m[(x, y)] = ('hi_rf_leaf', 2.2 + 2.2 * vnoise(x, y, 2.6, 87) - 0.15 * (y - top))


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    L = L_of(art)
    m = {}
    forest_top(m, L, art)
    cliff(m, L)
    pc = pool_cells(L)
    pool_rim(m, L)
    for p in pc:
        m[p] = ('pool', 0)
    trunks(m, L)
    canopy(m, L, art)
    roots(m, L)
    branches(m, L)
    plants(m, L, art)
    if not art:                                                     # nothing but sky behind the clock
        m = {p: v for p, v in m.items() if not (10 <= p[0] <= 54 and p[1] <= 24)}
    _STILL[art] = (m, set(pc))
    return _STILL[art]


# ---- what moves

def fall_shape(L, x, y):
    """Where (x, y) lies across the curtain: (u 0 left .. 1 right, depth t 0 lip .. 1 foot), or None."""
    F = L['fall']
    if y < F['top'] or y > F['bottom']:
        return None
    t = (y - F['top']) / (F['bottom'] - F['top'])
    bulge = 0.8 * smoothstep(t / 0.2)                               # the water leaps out over the lip
    a = F['x0'] - F['spread'] * t - bulge + 0.9 * (vnoise(0, y, 2.5, 91) - 0.5)
    b = F['x1'] + F['spread'] * t + bulge + 0.9 * (vnoise(1, y, 2.5, 92) - 0.5)
    if x + 0.5 < a or x + 0.5 > b:
        return None
    return (x + 0.5 - a) / (b - a), t, min(x + 0.5 - a, b - x - 0.5)


def fall_colour(L, x, y, P):
    """The curtain: broad strands down its length, and soft bands streaming down, 8 rows apart and a row a pose, so
    each pixel brightens and dims every eight poses. A smooth bright roll over the lip, lilac at its thin edges."""
    sh = fall_shape(L, x, y)
    if sh is None:
        return None
    u, t, edge = sh
    top = L['fall']['top']
    if y == top:
        return mix('#B4CCAE', '#F4F6E6', 0.5 + 0.5 * vnoise(x, 0, 2.0, 95))      # the glassy roll over the lip
    if y == top + 1:
        return shade('hi_rf_water', 9.6 + 0.4 * vnoise(x, 1, 2.0, 95))
    xs = x + 0.15 * y * (u - 0.5)
    strand = 0.65 * vnoise(xs, 0, 1.3, 93) + 0.35 * vnoise(xs, y * 0.08, 3.1, 96)
    ph = 0.3 * vnoise(x, 0, 4.0, 94)
    band = 0.5 + 0.5 * math.cos(2 * math.pi * ((y - P) / 8.0 + ph))
    s = (6.6 + 4.0 * (strand - 0.5) + 1.8 * (band - 0.5) * smoothstep((y - top - 1) / 4.0)
         + 0.8 * math.cos(math.pi * (u - 0.4)) - 0.6 * t)
    if y == top + 2:
        s -= 1.0                                                     # the roll's underside
    if edge < 1.0:
        s -= 2.4
    elif edge < 2.0:
        s -= 0.8
    s = round(min(10.0, s) * 2) / 2
    return shade('hi_rf_water', s)


_PUFFS = {}


def puffs(L, art):
    """The spray's billows along the fall's foot: (x, radius, phase), larger in the middle, uneven."""
    if art not in _PUFFS:
        S = L['spray']
        out = []
        n = 7
        for i in range(n):
            u = -1 + 2 * i / (n - 1)
            x = 32 + S['hw'] * 0.82 * u + 2.0 * (noise(i, 1, 103) - 0.5)
            r = S['h'] * (0.42 + 0.3 * (1 - u * u)) * (0.8 + 0.4 * noise(i, 2, 103))
            out.append((x, r, noise(i, 3, 103)))
        _PUFFS[art] = out
    return _PUFFS[art]


def spray(L, x, y, P, art):
    """The spray at (x, y): (thickness 0..1 in eighths, colour). Round billows sitting on the pool at the fall's foot,
    each swelling and easing twice a loop at its own time, and smaller puffs rising off them and thinning; the breeze
    swells them all and lifts the puffs higher. Cream on top where the sun catches it, blue-lilac underneath."""
    if not art and 10 <= x <= 54 and y <= 27:
        return 0.0, None
    S = L['spray']
    foot = L['foot']
    lift = breeze(P)
    best, col = 0.0, None
    cands = []
    for i, (px, r, ph) in enumerate(puffs(L, art)):
        mid = 1 - min(1.0, abs(px - 32) / S['hw'])
        rr = r * (1 + 0.14 * math.sin(2 * math.pi * (2 * P / POSES + ph))) + 1.6 * lift * (0.4 + 0.6 * mid)
        cands.append((px, foot - 0.35 * rr + 1.6 * (noise(i, 6, 103) - 0.5), rr, 1.0))
    for i in range(5):
        ph = (2 * P / POSES + i / 5 + 0.13 * noise(i, 4, 104)) % 1.0
        px = 32 + S['hw'] * 0.5 * (-1 + 2 * ((i * 3) % 5) / 4) + 2 * (noise(i, 5, 104) - 0.5)
        cy = foot - S['h'] * 0.35 - (S['h'] * 0.75 + 4.0 * lift) * ph
        r = 1.6 + 2.2 * ph + 0.8 * lift
        cands.append((px, cy, r, 0.9 * math.sin(math.pi * ph) ** 0.7))
    for (px, cy, r, k) in cands:
        dx, dy = x + 0.5 - px, (y + 0.5 - cy) * 1.15
        d = math.hypot(dx, dy) + 0.9 * (vnoise(x, y, 1.8, 105) - 0.5)
        a = k * smoothstep((r - d) / 1.8)
        if a > best:
            best = a
            v = (cy - y - 0.5) / max(1.0, r)
            col = mix(SPRAY_SHADE, SPRAY, smoothstep((v + 0.7) / 1.1))
    best *= 0.86 * smoothstep((foot + 3.5 + 3.0 * vnoise(x, 0, 2.0, 106) - y) / 4.0)
    # a thin mist lying over the pool's far half, drifting slowly, where the rainbow shows
    Pd = L['pool']
    near = (y + 0.5 - (Pd['cy'] - Pd['ry'])) / (2 * Pd['ry'])
    side = (x + 0.5 - Pd['cx']) / Pd['rx']
    if 0 < near < 0.75 and abs(side) < 0.9:
        m = (0.36 + 0.1 * lift) * (1 - smoothstep((near - 0.1 + 0.25 * side * side) / 0.4)) * (1 - side * side)
        m *= 0.75 + 0.25 * math.cos(2 * math.pi * (P / POSES + x / 26.0 + 0.3 * vnoise(x, y, 4.0, 107)))
        if m > best:
            best, col = m, mix(SPRAY_SHADE, SPRAY, 0.6)
    return round(min(1.0, best) * 8) / 8, col


def breeze(P):
    """The puff of breeze that lifts the spray: up over poses 7-12, settled by 20."""
    return pk.hold(P, POSES, (7, 12), (14, 21))


def bow_strength(P):
    """The rainbow brightens as the spray lifts, then fades a little below where it began, and comes back."""
    up = breeze(P)
    dip = pk.hold(P, POSES, (16, 21), (24, 30))
    return round((0.85 + 0.25 * up - 0.25 * dip) * 8) / 8


def pool_step(L, x, y, P):
    """The pool's step: deep green, lit pale toward the fall's foot where it mirrors the spray, rings spreading from
    the foot, one every eight poses."""
    Pd = L['pool']
    top = Pd['cy'] - Pd['ry']
    near = (y + 0.5 - top) / (2 * Pd['ry'])                         # 0 at the far edge, 1 at the near
    side = abs(x + 0.5 - Pd['cx']) / Pd['rx']
    s = 2.4 + 2.6 * (1 - near) ** 2 * (1 - 0.6 * side) + 0.6 * (vnoise(x * 0.5, y * 2, 3.0, 121) - 0.5)
    r = math.hypot(x + 0.5 - 32.0, (y + 0.5 - top) * 3.0)
    ring = pk.bump(r / 7.0 - P / 8.0, 0.4)
    s += 1.4 * ring * max(0.0, 1 - r / 34)
    return s


def bow_at(L, x, y):
    B = L['bow']
    d = math.hypot(x + 0.5 - B['cx'], y + 0.5 - B['cy'])
    u = (B['R'] - d) / B['w']
    if u < -0.25 or u > 1.25:
        return None
    ang = abs(math.atan2(x + 0.5 - B['cx'], B['cy'] - y - 0.5))    # 0 at the top of the arc
    ends = 1 - smoothstep((ang - 0.55) / 0.35)
    edge = smoothstep((u + 0.25) / 0.5) * smoothstep((1.25 - u) / 0.5)
    return max(0.0, min(1.0, u)), edge * ends


def bow_colour(u):
    i = u * (len(BOW) - 1)
    j = min(len(BOW) - 2, int(i))
    return mix(BOW[j], BOW[j + 1], i - j)


def luma(c):
    r, g, b = pk.rgb(c)
    return (0.299 * r + 0.587 * g + 0.114 * b) / 255.0


def lay_bow(f, L, art, strength):
    for y in range(N):
        for x in range(N):
            b = bow_at(L, x, y)
            if b is None:
                continue
            if not art and 10 <= x <= 54 and y <= 27:
                continue
            u, edge = b
            under = f[(x, y)]
            lu = luma(under)
            a = strength * edge * (0.72 - 0.3 * smoothstep((lu - 0.35) / 0.45))
            a = round(a * 10) / 10
            if a > 0:
                f[(x, y)] = mix(under, bow_colour(u), a)


# ---- the ʻapapane: crimson, black wings and tail, a curved black bill, a white vent. Facing right; mirrored.
BIRDS = {
    'perch': ['..RRb',
              '.KRR.',
              'KKRw.',
              '..k..'],
    'up':    ['.K...',
              '..KK.',
              'KRRRb',
              '..w..'],
    'level': ['.....',
              'KKK..',
              '.RRRb',
              '..w..'],
}
BCOL = {'R': '#D81E3C', 'K': '#18121E', 'b': '#2A1A1E', 'w': '#F0E6E0', 'k': '#3A2A2A'}


def put_bird(f, x, y, name, right):
    rows = BIRDS[name]
    if not right:
        rows = [r[::-1] for r in rows]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in BCOL and 0 <= x + i < N and 0 <= y + j < N:
                f[(x + i, y + j)] = BCOL[ch]


def bird_a(L, P):
    """The perched ʻapapane: at the first blossom, hops to the second over poses 5-6, back over poses 22-23."""
    (x1, y1), (x2, y2) = L['perchA']
    if 6 <= P <= 21:
        return x2, y2, 'perch', P < 15                              # at the tip's blossom; turns to watch the other
    if P == 5 or P == 22:
        return (x1 + x2) // 2, min(y1, y2) - 2, 'up', P == 5
    return x1, y1, 'perch', False                                    # at the first blossom, facing it


def bird_b(L, P, art):
    """The second ʻapapane: flits in from the left over poses 11-18, lands on the right branch, rests, and flies off
    to the right over poses 25-28."""
    bx, by = L['perchB']
    path = L['pathB']
    if 11 <= P < 11 + len(path):
        x, y = path[P - 11]
        return x, y, 'up' if P % 2 else 'level', True
    if 11 + len(path) <= P <= 25:
        return bx, by, 'perch', P >= 24                              # lands facing back toward the other
    if 26 <= P < 26 + len(L['offB']):
        x, y = L['offB'][P - 26]
        return x, y, 'up' if P % 2 == 0 else 'level', True
    return None


# ---- composing

_SKY = {}


def frame(k, art):
    P = pose(k)
    L = L_of(art)
    m, pc = still(art)
    f = {}
    for y in range(N):
        for x in range(N):
            v = m.get((x, y))
            if v is None:
                f[(x, y)] = sky(L, x, y)
            elif isinstance(v, str):
                f[(x, y)] = v
            elif v[0] == 'cave':
                f[(x, y)] = mix(CAVE[2], CAVE[0], smoothstep(v[1] / 5.0))
            elif v[0] == 'pool':
                f[(x, y)] = shade('hi_rf_pool', round(pool_step(L, x, y, P) * 2) / 2)
            else:
                f[(x, y)] = shade(v[0], round(v[1] * 2) / 2)
    # the curtain
    F = L['fall']
    for y in range(F['top'], F['bottom'] + 1):
        for x in range(N):
            c = fall_colour(L, x, y, P)
            if c:
                f[(x, y)] = c
    # the spray, over the curtain's foot and the pool
    top = L['foot'] - L['spray']['h'] * 2 - 6
    for y in range(max(0, int(top)), N):
        for x in range(N):
            a, col = spray(L, x, y, P, art)
            if a > 0:
                f[(x, y)] = mix(f[(x, y)], col, a)
    lay_bow(f, L, art, bow_strength(P))
    for b in (bird_a(L, P), bird_b(L, P, art)):
        if b:
            put_bird(f, *b)
    return f


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'falls')


KEYS = [0, 9, 16, 21, 25, 30, 37, 43]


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


def bird_sheet():
    """Every bird pose at 8x on three grounds (sky, leaf, water), and both birds' crops over the loop."""
    names = list(BIRDS)
    grounds = ['#F6DCB0', shade('hi_rf_leaf', 3.0), shade('hi_rf_water', 4.5)]
    im = Image.new('RGB', (len(names) * 2 * 8 * 8, len(grounds) * 7 * 8), (36, 36, 36))
    for gi, g in enumerate(grounds):
        for ni, name in enumerate(names):
            for di, right in enumerate((True, False)):
                f = {}
                put_bird(f, 1, 1, name, right)
                x0 = (ni * 2 + di) * 64
                for y in range(7):
                    for x in range(8):
                        c = pk.rgb(f.get((x, y), g))
                        for yy in range(8):
                            for xx in range(8):
                                im.putpixel((x0 + x * 8 + xx, gi * 56 + y * 8 + yy), tuple(int(v) for v in c))
    im.save(os.path.join(pk.DESIGNS, SLUG, 'birds-8x.png'))
    im.resize((im.width // 4, im.height // 4), Image.NEAREST).save(os.path.join(pk.DESIGNS, SLUG, 'birds-2x.png'))


KEEP = ([pk.stops_colour(SKY_FACE, y) for y in range(30)] + [pk.stops_colour(SKY_ART, y) for y in range(12)])

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS[:4]
        sheet = Image.new('RGB', (len(ks) * 520 + len(ks) * 140, 520 * 2), (30, 30, 30))
        for col, k in enumerate(ks):
            for row, art in enumerate((True, False)):
                im = Image.new('RGB', (N, N))
                for p, c in frame(k, art).items():
                    if 0 <= p[0] < N and 0 <= p[1] < N:
                        im.putpixel(p, tuple(int(v) for v in pk.rgb(c)))
                sheet.paste(im.resize((512, 512), Image.NEAREST), (col * 520, row * 520))
                sheet.paste(im, (len(ks) * 520 + col * 140, row * 520))
                sheet.paste(im.resize((128, 128), Image.NEAREST), (len(ks) * 520 + col * 140, row * 520 + 80))
        sheet.save(os.path.join(pk.DESIGNS, SLUG, 'quick.png'))
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, skies={'morning sky': SKY_FACE}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    bird_sheet()
    pk.finish(problems, code)
