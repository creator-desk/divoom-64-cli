"""road-to-hana: Road to Hāna, a design of the Hawaii series.

The picture. Deep in the rainforest on the road to Hāna, late in the afternoon. A narrow one-lane bridge of grey
stone with a low parapet arches over the stream, seen from the side. Behind it lies a round pool, glowing green, and
behind the pool a waterfall drops in a white ribbon over black lava rock draped with ferns. Through the bridge's
arch the lit green water shows, and the stream runs out towards us between ferns, red ginger and a heliconia's
hanging red and yellow bracts. Tall rainbow eucalyptus trunks stand at both sides, their bark streaked in vertical
bands of lime, orange, teal, maroon and violet, and the forest roof closes overhead, dark green, with the low gold
sun coming through it in gaps, shafts and dapples.

The loop, 48 frames at 200 ms (9.6 s), told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the bridge, the waterfall pouring, and the left-hand trunks
glowing in a shaft of gold light. The waterfall pours all the time in soft streaks that cross each pixel slowly,
and rings spread over the pool from its foot. The shaft slides slowly to the right, lighting the bark band by band
as it crosses each trunk, reaches the right-hand trunks and fades there, and a new one swells up on the left, where
the loop began. A mongoose darts out of the ferns at the left end along the parapet, stops in the middle, looks
round, and runs on into the ferns at the right. Later a red ʻapapane-like bird flits from a branch of the left trunk
to one of the right, and back home before the loop ends.

The face. The clock and the date sit on the shaded forest roof, dark green and still, in the light pair. Nothing at
x 10-54 above row 28 changes: the trunks rise in the side columns, and the waterfall, the pool and the bridge lie
below. The shaft's light fades out over 4 px before the still band.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'road-to-hana'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Road to Hāna", "category": "nature",
        "description": "A small stone bridge on the road to Hāna crosses a green pool below a waterfall, between "
                       "rainbow eucalyptus trunks, as a mongoose darts across. #maui #hawaii #pixelart"}

# the light pair, for the shaded forest roof
TEXT = ('#FFF8E0', '#FFDC7C')

pk.register_ramps({
    # the forest's leaves: deep blue-green shade, moss, warm yellow-green, gold where the sun catches them
    'hi_hana_leaf': pk.make_ramp(['#061A1A', '#0C2C22', '#164626', '#2C6A2C', '#5A9234', '#9CB83C', '#E2D272',
                                  '#FFEAB0'], 13),
    # black lava rock, wet: violet-black to a grey sheen
    'hi_hana_lava': pk.make_ramp(['#100C1A', '#1E1A2C', '#302A3C', '#463E50', '#665C66', '#928684']),
    # the pool: deep jade to a glowing pale green
    'hi_hana_pool': pk.make_ramp(['#062A2C', '#0C4A40', '#147054', '#2A9868', '#5CC080', '#A8E4A4', '#EAFAD4'], 13),
    # the bridge's grey stone: lilac shade, warm grey, cream where the sun catches the coping
    'hi_hana_stone': pk.make_ramp(['#1E1C2C', '#3A3848', '#5C5A68', '#848088', '#ACA4A2', '#D4C8B8', '#FCECCC'], 13),
    # rainbow eucalyptus bark, each band shadow .. lit
    'hi_hana_lime':   pk.make_ramp(['#1A2E18', '#38601C', '#6E9E24', '#AED240', '#E8F890']),
    'hi_hana_orange': pk.make_ramp(['#3A1612', '#7A3016', '#C46020', '#F49A40', '#FFD890']),
    'hi_hana_teal':   pk.make_ramp(['#0A2630', '#124E58', '#1E8884', '#56C2AC', '#BCF0DA']),
    'hi_hana_maroon': pk.make_ramp(['#220A1A', '#4A1628', '#782438', '#A84650', '#E0887E']),
    'hi_hana_violet': pk.make_ramp(['#1A1232', '#34205C', '#583A8E', '#8A68BE', '#C6AEE6']),
    'hi_hana_bark':   pk.make_ramp(['#1E2426', '#3C4644', '#647064', '#98A08A', '#D8D8B8']),
})

BARK = ['hi_hana_lime', 'hi_hana_orange', 'hi_hana_teal', 'hi_hana_maroon', 'hi_hana_violet', 'hi_hana_bark']

# The forest roof behind the clock: deep green, a touch lighter low down.
CANOPY = [(0, '#0A2420'), (12, '#0C2A22'), (24, '#0E3024'), (30, '#12382A')]
GOLD = '#FFD27A'
HAZE = '#FFE6A8'
SKYGAP = ['#FFF4D2', '#FCE2A4', '#F2C27E']                    # the sky through the roof: cream, gold, apricot
FOAM = '#F4FCF4'


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


# ---- each version's layout

ART = dict(roof=13, cliff=[(14, 30), (17, 19), (22, 14), (27, 12), (30, 10), (36, 10), (40, 13), (45, 15),
                           (50, 22), (52, 34)],
           fall=dict(x0=30.5, x1=34.5, top=10, bottom=39, w0=3.0, w1=6.0),
           pool=dict(cx=32.0, cy=40.0, rx=21.0, ry=5.0),
           bridge=dict(x0=10, x1=54, top=44, rise=2.0, arch_cx=32.0, arch_r=8.5, arch_base=58, spring=52),
           trunks=[dict(x=4.5, w=10.0, lean=-0.04, seed=1, top=0), dict(x=59.5, w=10.0, lean=0.04, seed=2, top=0),
                   dict(x=13.0, w=3.2, lean=0.02, seed=3, top=0), dict(x=50.5, w=3.0, lean=-0.02, seed=4, top=0)],
           branches=[((9, 24), (16, 18)), ((55, 27), (47, 21))],
           perch=[(13, 17), (47, 20)],
           car=(13, 39), mongoose_row=40, stream=57)

FACE = dict(roof=28, cliff=[(16, 40), (19, 32), (24, 29), (28, 28), (31, 28), (35, 28), (39, 28), (44, 30),
                            (48, 34), (50, 42)],
            fall=dict(x0=30.5, x1=33.5, top=28, bottom=43, w0=3.0, w1=5.0),
            pool=dict(cx=32.0, cy=44.5, rx=20.0, ry=3.6),
            bridge=dict(x0=11, x1=53, top=48, rise=1.6, arch_cx=32.0, arch_r=6.5, arch_base=61, spring=56),
            trunks=[dict(x=4.0, w=9.0, lean=-0.03, seed=1, top=0), dict(x=59.5, w=9.0, lean=0.03, seed=2, top=0)],
            branches=[((7, 38), (13, 33)), ((57, 37), (50, 33))],
            perch=[(11, 33), (49, 33)],
            car=(12, 43), mongoose_row=44, stream=60)


def L_of(art):
    return ART if art else FACE


def interp(points, x):
    if x <= points[0][0]:
        return points[0][1]
    if x >= points[-1][0]:
        return points[-1][1]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return points[-1][1]


# ---- the still picture, as materials: {(x, y): ('ramp', step)} or '#colour'

def roof_back(art, x, y):
    """What lies behind everything: on the face the still dark roof; on the art version the far forest, hazed blue
    green, with gaps of gold sky high up."""
    if not art:
        return ('hi_hana_leaf', 1.2 + 1.2 * vnoise(x, y, 3.0, 7) + 0.04 * y)
    v = vnoise(x, y, 4.0, 3)
    return ('hi_hana_leaf', 2.4 + 1.8 * v + 0.03 * y)


def cliff(m, L):
    """Black lava rock round the pool, with the fall's notch, its faces stepped by vnoise, ferns hanging from its
    ledges in uneven tongues."""
    pts = L['cliff']
    P = L['pool']
    for x in range(pts[0][0], pts[-1][0] + 1):
        top = interp(pts, x) + 1.6 * (vnoise(x, 0, 2.0, 21) - 0.5)
        for y in range(int(math.ceil(top)), int(P['cy']) + 2):
            band = (y + int(5 * noise(x // 4, 1, 27))) // 5          # columnar faces, each cut at its own height
            col = (x + int(3 * noise(band, 2, 28))) // 4
            face = noise(col, band, 22)
            s = 1.5 + 2.6 * face + 0.6 * (vnoise(x, y, 1.5, 29) - 0.5) + (0.6 if x < 32 else 0.0)
            if (x + int(3 * noise(band, 2, 28))) % 4 == 0:
                s += 1.3                                             # a lit edge on each column's left
            if abs(x - 32) < 6:
                s += 0.9 * (1 - abs(x - 32) / 6)                     # wet beside the fall
            m[(x, y)] = ('hi_hana_lava', s)
    # ferns draped over the rock: tongues hanging from the lip and from two ledges
    rng = [(x, interp(pts, x)) for x in range(pts[0][0], pts[-1][0] + 1)]
    for x, top in rng:
        if abs(x - 32.5) < 4.5:
            continue
        ln = 1 + int(6 * vnoise(x, 1, 1.7, 23) ** 1.4)
        for j in range(ln + 1):
            y = int(math.ceil(top)) + j
            s = 6.2 - 0.7 * j + 1.4 * vnoise(x, y, 1.3, 24) + (0.8 if x < 32 else -0.4)
            m[(x, y)] = ('hi_hana_leaf', s)
    for (lx, ly, w) in ledges(L):
        for x in range(lx, lx + w):
            e = min(x - lx, lx + w - 1 - x)
            y0 = ly + (1 if e == 0 else 0) + (1 if noise(x, ly, 27) < 0.3 else 0)
            ln = 1 + int(4 * noise(x, ly, 25)) + min(e, 2)
            for j in range(ln):
                m[(x, y0 + j)] = ('hi_hana_leaf', 6.0 - 0.9 * j + 1.2 * vnoise(x, j, 1.2, 26))


def ledges(L):
    top = L['cliff'][len(L['cliff']) // 2][1]
    h = L['pool']['cy'] - top
    return [(18, int(top + 0.45 * h), 7), (40, int(top + 0.35 * h), 7), (22, int(top + 0.75 * h), 4),
            (41, int(top + 0.7 * h), 6)]


def pool_cells(L):
    P = L['pool']
    out = []
    for y in range(int(P['cy'] - P['ry']) - 1, int(P['cy'] + P['ry']) + 2):
        for x in range(int(P['cx'] - P['rx']) - 1, int(P['cx'] + P['rx']) + 2):
            d = math.hypot((x + 0.5 - P['cx']) / P['rx'], (y + 0.5 - P['cy']) / P['ry'])
            if d <= 1.0 and y >= P['cy'] - P['ry'] + 1.2:
                out.append((x, y))
    return out


def parapet_top(B, x):
    """The parapet's top row at column x: a gentle hump over the arch."""
    u = (x - B['arch_cx']) / ((B['x1'] - B['x0']) / 2)
    return B['top'] + B['rise'] * u * u


def bridge(m, L):
    """The bridge, side on: a coping row, a low parapet of stones in uneven courses, the spandrel wall, the arch's
    ring of wedge stones and the dark opening under it. The sun from the left lights the coping and the left of each
    stone."""
    B = L['bridge']
    cx, r, base = B['arch_cx'], B['arch_r'], B['arch_base']
    for x in range(B['x0'], B['x1'] + 1):
        top = int(round(parapet_top(B, x)))
        end = min(x - B['x0'], B['x1'] - x)
        for y in range(top, N):
            dx = x + 0.5 - cx
            dy = base - (y + 0.5)
            d = math.hypot(dx, max(0.0, dy) if y + 0.5 < base else 0.0)
            under = abs(dx) < r and (y + 0.5 >= base - math.sqrt(max(0.0, r * r - dx * dx)))
            ring = abs(dx) < r + 2.2 and not under and (y + 0.5 >= base - math.sqrt(max(0.0, (r + 2.2) ** 2 - dx * dx)))
            if under:
                m[(x, y)] = ('arch', d)
                continue
            if y == top:
                s = 10.0 - 0.06 * abs(x - 20) + 0.6 * (vnoise(x, y, 1.5, 41) - 0.5)
                m[(x, y)] = ('hi_hana_stone', s)
                continue
            if y == top + 1:
                m[(x, y)] = ('hi_hana_stone', 4.0 + 0.5 * vnoise(x, y, 1.5, 42))      # the coping's shadow line
                continue
            if ring:
                ang = math.atan2(-(base - (y + 0.5)), dx)
                seg = int((ang + math.pi) / (math.pi / 9.0))
                s = 6.6 + (0.9 if seg % 2 else 0.0) + (0.9 if dx < 0 else -0.4)
                inner = math.hypot(dx, base - (y + 0.5)) < r + 0.9
                if inner:
                    s -= 1.6 if dx > 0 else 0.4
                m[(x, y)] = ('hi_hana_stone', s)
                continue
            # coursed stones: each course cut at its own places
            course = (y - top - 2) // 2
            off = int(7 * noise(course, 3, 43))
            ln = 4 + int(3 * noise(course, 4, 44))
            cell = (x + off) // ln
            joint = (x + off) % ln == 0 or (y - top - 2) % 2 == 1 and noise(cell, course, 45) < 0.35
            s = 6.2 + 1.4 * (noise(cell, course, 46) - 0.5) + 0.6 * (vnoise(x, y, 2.0, 47) - 0.5)
            s += 0.5 * (1 - min(1, end / 6))
            if joint:
                s -= 1.3
            if vnoise(x * 0.7, y, 2.5, 48) > 0.72:                 # moss
                m[(x, y)] = ('hi_hana_leaf', 4.2 + 1.2 * vnoise(x, y, 1.2, 49))
                continue
            m[(x, y)] = ('hi_hana_stone', s)


def trunk_span(T, y):
    c = T['x'] + T['lean'] * (y - 40)
    w = T['w'] * (0.86 + 0.14 * y / N)
    return c - w / 2, c + w / 2


HUES = ['hi_hana_lime', 'hi_hana_teal', 'hi_hana_violet', 'hi_hana_maroon', 'hi_hana_orange', 'hi_hana_lime',
        'hi_hana_bark', 'hi_hana_teal', 'hi_hana_orange', 'hi_hana_maroon']


def bark_ramp(T, xr, y):
    """Which colour the bark is at xr pixels from the trunk's left edge and row y: a hue that changes fast across
    the trunk and slowly along it, so each colour is a long vertical streak with wandering, pointed ends."""
    sd = T['seed']
    xr = xr + 1.2 * (vnoise(y * 0.08, sd, 2.0, 64) - 0.5)
    h = vnoise(xr / 1.5, y / 24.0, 1.0, 60 + sd) + 0.08 * vnoise(xr / 3.0, y / 9.0, 1.0, 70 + sd)
    return HUES[int(h * 15) % len(HUES)]


def trunks(m, L):
    """Rainbow eucalyptus: each trunk a round column whose bark is streaked in vertical bands of lime, orange,
    teal, maroon, violet and grey-green, each streak of its own width and length, wandering a little; rounded by
    the light from the left."""
    for T in L['trunks']:
        for y in range(T['top'], N):
            a, b = trunk_span(T, y)
            for x in range(int(math.floor(a)), int(math.ceil(b))):
                if not 0 <= x < N:
                    continue
                u = (x + 0.5 - a) / (b - a)                         # 0 at the left edge, 1 at the right
                if u < 0 or u > 1:
                    continue
                ramp = bark_ramp(T, x + 0.5 - a, y)
                lit = math.cos(math.pi * (u - 0.3)) if T['w'] > 5 else 0.6 - 0.6 * u
                s = 3.6 + 2.6 * lit + 0.5 * (vnoise(x, y * 0.3, 1.5, T['seed'] + 62) - 0.5)
                if u > 0.86 or u < 0.06:
                    s -= 1.2                                         # the round edges fall into shade
                if T['w'] < 5:
                    s -= 0.8                                         # the thin trunks stand farther back
                m[(x, y)] = (ramp, s)


def branches(m, L):
    for (x0, y0), (x1, y1) in L['branches']:
        for i, (x, y) in enumerate(pk.line(x0, y0, x1, y1)):
            m[(x, y)] = ('hi_hana_bark', 3.2 + 0.4 * (i % 2))
            if i > 2:
                m[(x, y + 1)] = ('hi_hana_bark', 2.0)
        # a tuft of leaves at the tip, below and beyond the perch
        for dx in range(-2, 3):
            for dy in range(0, 3):
                if abs(dx) + dy < 3 and noise(dx, dy, x1) < 0.8:
                    q = (x1 + dx + (2 if x1 > x0 else -2), y1 + dy)
                    m[q] = ('hi_hana_leaf', 5.5 - dy + vnoise(q[0], q[1], 1.2, 63))


def roof(m, L, art):
    """The forest roof overhead: heavy leaf masses at the top, lit gold on their upper left, with gaps of sky on the
    art version. On the face it is the still band behind the clock, dark and even."""
    for x in range(N):
        edge = L['roof'] + 3.0 * (vnoise(x, 0, 3.0, 71) - 0.5) + 2.0 * (vnoise(x, 1, 1.4, 72) - 0.5)
        if not art and not 10 <= x <= 54:
            edge = 5 + 3.0 * vnoise(x, 2, 2.0, 76)                   # the trunks rise in the side columns
        for y in range(0, int(edge) + 1):
            if not art and 10 <= x <= 54:
                lump = vnoise(x, y, 3.5, 73)
                s = 1.3 + 1.3 * lump + 0.03 * y
                if y > edge - 2:
                    s += 0.8
                m[(x, y)] = ('hi_hana_leaf', s)
                continue
            lump = vnoise(x, y, 3.0, 74)
            hi = vnoise(x - 1, y - 1, 3.0, 74)
            s = 1.6 + 2.2 * lump + 2.4 * max(0.0, lump - hi) * 4 + (1.0 if y > edge - 2 else 0)
            if art:
                g = vnoise(x, y * 1.3, 5.0, 75) - (0.6 + 0.022 * y) - 0.25 * max(0.0, 1 - abs(x - 32) / 10)
                if g > 0:                                            # a gap in the roof: gold sky
                    m[(x, y)] = mix(SKYGAP[1], SKYGAP[0], smoothstep(g / 0.1)) if y < 7 else \
                        mix(SKYGAP[2], SKYGAP[1], smoothstep(g / 0.1))
                    continue
                if g > -0.05:
                    s = max(s, 7.5)                                  # leaves round a gap, lit from behind
            m[(x, y)] = ('hi_hana_leaf', s)


def plants(m, L, art):
    """The near bank: fern fronds arching out of both corners, red ginger torches on the left, a heliconia's hanging
    red bracts with yellow tips on the right, and leaves at both ends of the bridge."""
    S = L['stream']
    # fern fronds: an arch of a rachis with leaflets either side
    fronds = ([(10, 63, -1, 14, 0.9), (16, 63, 1, 12, 1.1), (4, 60, 1, 14, 0.7), (60, 63, 1, 15, 0.9),
               (50, 63, -1, 12, 1.0), (56, 59, -1, 13, 0.75)] if art else
              [(10, 63, -1, 11, 0.9), (15, 63, 1, 9, 1.1), (60, 63, 1, 11, 0.9), (50, 63, -1, 9, 1.0)])
    for (x0, y0, d, ln, curl) in fronds:
        for i in range(ln):
            t = i / ln
            x = x0 + d * i * 0.9
            y = y0 - ln * 0.55 * math.sin(math.pi * t * 0.8) * curl + 0.25 * i * t
            leaf = int(round(2.6 * (1 - t) + 0.6))
            for j in range(-leaf, leaf + 1):
                q = (int(round(x)), int(round(y + j * 0.9)) + (1 if j > 0 else 0))
                if 0 <= q[0] < N and 0 <= q[1] < N:
                    lit = 7.0 - 0.9 * abs(j) - 1.5 * t + (0.6 if j < 0 else -0.4) + 0.7 * vnoise(q[0], q[1], 1.1, 81)
                    m[q] = ('hi_hana_leaf', lit if (i + j) % 3 else lit - 1.4)
    # bank greenery at the bridge's ends and at the waterline
    B = L['bridge']
    for (bx, w) in ((B['x0'] - 2, 7), (B['x1'] - 4, 7)):
        top = int(parapet_top(B, bx + 3)) - 2
        for x in range(bx, bx + w):
            h = 3 + int(4 * vnoise(x, 2, 1.6, 82))
            for y in range(top - h // 2, top + 9):
                if (x - bx - w / 2) ** 2 / (w * w / 4) + ((y - top - 3) / (h + 2)) ** 2 < 1.0:
                    m[(x, y)] = ('hi_hana_leaf', 4.5 + 2.2 * vnoise(x, y, 1.6, 83) - 0.2 * (y - top))
    # red ginger: torches of red on short stems, left bank
    gingers = [(19, S + 1), (22, S + 3)] if art else [(19, S + 1)]
    for gx, gy in gingers:
        for j, row in enumerate(['.r.', 'rRr', 'rRr', 'rRr', '.g.', '.g.']):
            for i, ch in enumerate(row):
                q = (gx + i - 1, gy - 5 + j)
                if ch == 'r':
                    m[q] = '#B8243A'
                elif ch == 'R':
                    m[q] = '#F04A4A'
                elif ch == 'g':
                    m[q] = ('hi_hana_leaf', 4.0)
    # heliconia: a hanging zigzag of red bracts with yellow lips, right bank
    hx, hy = (45, S - 1) if art else (45, S - 2)
    for j in range(5 if art else 4):
        bx = hx + (1 if j % 2 else -1)
        m[(hx, hy + j)] = ('hi_hana_leaf', 3.4)
        m[(bx, hy + j)] = '#E8283A'
        m[(bx + (1 if j % 2 else -1), hy + j)] = '#FFD23A'


def arch_colour(d, L, y, x):
    """Inside the arch: deep shade at the crown, the lit green water of the pool showing low down through it."""
    B = L['bridge']
    low = (y + 0.5 - (B['arch_base'] - 3)) / 3
    c = mix('#0A1418', '#14302C', smoothstep(1 - d / B['arch_r']))
    if low > 0:
        c = mix(c, shade('hi_hana_pool', 6.5 - 2 * abs(x + 0.5 - B['arch_cx']) / B['arch_r']), smoothstep(low) * 0.85)
    return c


def stream_cells(L):
    B = L['bridge']
    out = []
    for y in range(B['arch_base'] - 1, N):
        half = B['arch_r'] + 1.5 * (y - B['arch_base'] + 1)
        for x in range(N):
            if abs(x + 0.5 - B['arch_cx']) < half:
                out.append((x, y))
    return out


_STILL = {}


def still(art):
    """The still picture as materials, back to front."""
    if art in _STILL:
        return _STILL[art]
    L = L_of(art)
    m = {}
    cliff(m, L)
    trunks_back = dict(L, trunks=[T for T in L['trunks'] if T['w'] < 5])
    trunks(m, trunks_back)
    pc = pool_cells(L)
    for p in pc:
        m[p] = ('pool', 0)
    bridge(m, L)
    for p in stream_cells(L):
        if p not in m or m[p][0] == 'arch' and p[1] >= L['bridge']['arch_base']:
            m[p] = ('stream', 0)
    trunks(m, dict(L, trunks=[T for T in L['trunks'] if T['w'] >= 5]))
    branches(m, L)
    roof(m, L, art)
    plants(m, L, art)
    # the bank under everything else: dark undergrowth
    for y in range(N):
        for x in range(N):
            if (x, y) not in m and y > L['roof']:
                v = vnoise(x, y, 2.2, 91)
                m[(x, y)] = ('hi_hana_leaf', 2.2 + 2.4 * v - (0.03 * (y - L['roof']) if y > 50 else 0))
    _STILL[art] = (m, pc)
    return _STILL[art]


# ---- what moves

def shaft(P):
    """The gold shaft: (its middle across the slanted band, its strength). It lies on the left trunk at frame 0,
    slides right over poses 1-22, lights the right trunk, fades there, and a new one swells up on the left."""
    left, right = -9.0, 46.0
    if P <= 24:
        c = left + (right - left) * smoothstep((P - 1) / 21)
        a = 1.0 - smoothstep((P - 21) / 4)
    else:
        c = left
        a = smoothstep((P - 25) / 6)
    return c, a


SLOPE = 0.34
HALF = 6.0


def shaft_at(x, y, P, art):
    c, a = shaft(P)
    if a <= 0:
        return 0.0
    u = x + 0.5 - SLOPE * y - c
    w = smoothstep((HALF - abs(u)) / 2.6)
    if not art:
        dx = max(10 - x, x - 54, 0)
        dy = max(y - 27, 0)
        out = max(dx, dy)
        w *= smoothstep(out / 4.0)
    return a * w


def dapple(x, y, P):
    """Still spots of sun on the leaves, each swelling and fading slowly once a loop at its own time."""
    if noise(x // 2, y // 2, 101) < 0.86 or (x % 2 and y % 2):
        return 0.0
    return pk.bump(P / POSES - noise(x // 2, y // 2, 102), 0.5)


def fall_colour(L, x, y, P):
    """The waterfall's ribbon: soft streaks falling one row a pose, eight rows apart, so each pixel brightens and
    dims every eight poses; grey-lilac at its edges, white in the middle. Returns None off the ribbon."""
    F = L['fall']
    t = (y - F['top']) / max(1, F['bottom'] - F['top'])
    w = F['w0'] + (F['w1'] - F['w0']) * t
    cx = (F['x0'] + F['x1']) / 2 + 0.4 * math.sin(t * 3)
    u = (x + 0.5 - (cx - w / 2)) / w
    if u < 0 or u > 1 or y < F['top'] or y > F['bottom']:
        return None
    ph = noise(int(x), 3, 111)
    st = 0.5 + 0.5 * math.cos(2 * math.pi * ((y - P) / 8.0 + ph))
    edge = min(u, 1 - u) * w
    c = mix('#B8C8D4', '#FFFDF4', 0.35 + 0.65 * st)
    if edge < 0.8:
        c = mix(c, '#8C94B0', 0.5)
    if y < F['top'] + 1:
        c = mix(c, '#E6F2EC', 0.5)
    return c


def pool_step(L, x, y, P):
    """The pool's ramp step: glowing jade, brightest where the fall lands and in the middle, rings spreading from
    the foot of the fall, one ring every eight poses, four a loop."""
    Pd = L['pool']
    F = L['fall']
    fx = (F['x0'] + F['x1']) / 2
    d = math.hypot((x + 0.5 - Pd['cx']) / Pd['rx'], (y + 0.5 - Pd['cy']) / Pd['ry'])
    s = 7.6 - 3.6 * d ** 1.6 + 0.6 * (vnoise(x, y, 3.0, 121) - 0.5)
    r = math.hypot(x + 0.5 - fx, (y + 0.5 - (Pd['cy'] - Pd['ry'] + 1.4)) * 3.2)
    ring = pk.bump(r / 7.0 - P / 8.0, 0.45)
    s += 1.6 * ring * max(0.0, 1 - r / 26)
    return s


def stream_step(L, x, y, P):
    """The stream running out under the arch towards us: darker jade with slow streaks running down."""
    B = L['bridge']
    z = (y - B['arch_base']) / max(1, N - B['arch_base'])
    off = abs(x + 0.5 - B['arch_cx']) / (B['arch_r'] + 1.5 * (y - B['arch_base'] + 1))
    s = 5.4 - 1.8 * off ** 2 - 0.8 * z
    s += 1.1 * pk.bump(y / 6.0 - P / 8.0 + 0.4 * noise(x // 2, 1, 131), 0.4) * (0.6 + 0.4 * noise(x, 2, 132))
    return s


def fall_foot(L, x, y, P):
    """White water where the fall meets the pool."""
    F = L['fall']
    fx = (F['x0'] + F['x1']) / 2
    dy = y - F['bottom']
    if not -1 <= dy <= 2:
        return 0.0
    half = F['w1'] / 2 + 2 - dy * 0.6
    d = abs(x + 0.5 - fx)
    if d > half:
        return 0.0
    return smoothstep((half - d) / 1.5) * (1 - 0.25 * max(0, dy)) * (0.85 + 0.15 * math.cos(2 * math.pi * (P / 8 + d / 5)))


# the mongoose, side on, facing right: running (two poses), standing, and looking round (head turned to us)
MONGOOSE = {
    'run1': ['..........hE.',
             'TTt.bbbbbbhhN',
             '..tbbbbbbbb..',
             '....l....l...'],
    'run2': ['..........hE.',
             '.TTtbbbbbbhhN',
             '...bbbbbbbb..',
             '...l......l..'],
    'stand': ['.........hE.',
              '.TTbbbbbbhhN',
              'T..bbbbbbb..',
              '...l..l.l...'],
    'look': ['.........eh.',
             '.TTbbbbbbhh.',
             'T..bbbbbbb..',
             '...l..l.l...'],
}
MCOL = {'b': '#8A6038', 'h': '#B08654', 'E': '#1A1210', 'e': '#1A1210', 'N': '#2A1C14', 'T': '#5E4028',
        't': '#7A5434', 'l': '#4A3220'}


def mongoose(f, L, P):
    """Out of the ferns at the left end at pose 6, along the parapet, a stop in the middle at pose 11 and a look
    round, and on into the ferns at the right by pose 21."""
    B = L['bridge']
    mid = B['arch_cx'] - 6
    path = {6: (B['x0'] - 2, 'run1'), 7: (B['x0'] + 2, 'run2'), 8: (B['x0'] + 6, 'run1'), 9: (mid - 6, 'run2'),
            10: (mid - 2, 'run1'), 11: (mid, 'stand'), 12: (mid, 'stand'), 13: (mid, 'look'), 14: (mid, 'look'),
            15: (mid, 'look'), 16: (mid, 'stand'), 17: (mid + 4, 'run1'), 18: (mid + 8, 'run2'),
            19: (mid + 12, 'run1'), 20: (mid + 16, 'run2'), 21: (mid + 20, 'run1')}
    if P not in path:
        return
    x0, name = path[P]
    rows = MONGOOSE[name]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in MCOL:
                x = x0 + i
                y = int(round(parapet_top(B, x0 + 5))) - len(rows) + j
                if B['x0'] + 1 <= x <= B['x1'] - 3:
                    f[(x, y)] = MCOL[ch]


# the bird: perched (facing in) and flying
BIRD = {
    'sitR': ['.RRb', 'KRRR', 'K.w.'],
    'sitL': ['bRR.', 'RRRK', '.w.K'],
    'flyR': ['.KK..', 'RRRRb', '.RRK.'],
    'flyR2': ['.....', 'RRRRb', 'KRRK.'],
    'flyL': ['..KK.', 'bRRRR', '.KRR.'],
    'flyL2': ['.....', 'bRRRR', '.KRRK'],
}
BCOL = {'R': '#E0283C', 'K': '#1E1420', 'b': '#2A1C20', 'w': '#F4EEE6'}


def bird(f, L, P, art):
    """Perched on the left branch; flits to the right one over poses 23-26, and home over poses 28-31."""
    (ax, ay), (bx, by) = L['perch']
    if P < 23 or P >= 31:
        x, y, name = ax, ay - 2, 'sitR'
    elif P == 27:
        x, y, name = bx - 3, by - 2, 'sitL'
    else:
        if P < 27:
            u, go = (P - 22) / 5, True
        else:
            u, go = (P - 27) / 4, False
        sx, sy, ex, ey = (ax, ay, bx - 3, by) if go else (bx - 3, by, ax, ay)
        x = sx + (ex - sx) * u
        y = sy - 2 + (ey - sy) * u - (11.0 if art else 3.0) * math.sin(math.pi * u)
        name = ('flyR' if go else 'flyL') + ('2' if P % 2 else '')
        x, y = int(round(x)), int(round(y))
    for j, row in enumerate(BIRD[name]):
        for i, ch in enumerate(row):
            if ch in BCOL:
                f[(x + i, y + j)] = BCOL[ch]


# ---- composing

LIFT = {'hi_hana_leaf': 2.2, 'hi_hana_lava': 0.8, 'hi_hana_stone': 1.8}


def resolve(L, p, v, P, art, light):
    x, y = p
    if isinstance(v, str):
        return mix(v, HAZE, 0.25 * light) if light else v
    kind, s = v
    if kind == 'arch':
        return arch_colour(s, L, y, x)
    if kind == 'pool':
        s = pool_step(L, x, y, P) + 1.6 * light
        c = shade('hi_hana_pool', round(s * 2) / 2)
        a = fall_foot(L, x, y, P)
        return mix(c, FOAM, round(a * 4) / 4) if a > 0.05 else c
    if kind == 'stream':
        s = stream_step(L, x, y, P) + 1.2 * light
        return shade('hi_hana_pool', round(s * 2) / 2)
    lift = LIFT.get(kind, 2.4)                                       # the bark glows in the shaft
    if kind == 'hi_hana_leaf' and y > L['roof'] + 2 and (art or not (10 <= x <= 54 and y <= 30)):
        s += 1.6 * dapple(x, y, P)
    s = s + lift * light
    c = shade(kind, round(s * 2) / 2)
    if light > 0.05:
        c = mix(c, GOLD, 0.12 * light)
    return c


def frame(k, art):
    P = pose(k)
    L = L_of(art)
    m, pc = still(art)
    f = {}
    for y in range(N):
        for x in range(N):
            p = (x, y)
            v = m.get(p) or roof_back(art, x, y)
            light = shaft_at(x, y, P, art)
            light = round(light * 4) / 4
            f[p] = resolve(L, p, v, P, art, light)
    # the waterfall over the rock
    F = L['fall']
    for y in range(F['top'], F['bottom'] + 1):
        for x in range(int(F['x0']) - 3, int(F['x1']) + 4):
            c = fall_colour(L, x, y, P)
            if c:
                f[(x, y)] = c
    # a faint haze in the air where the shaft passes, over the dark parts only
    mongoose(f, L, P)
    bird(f, L, P, art)
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'forest')


KEYS = [0, 9, 16, 21, 24, 30, 37, 43]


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


KEEP = [pk.stops_colour(CANOPY, y) for y in range(28)]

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
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'forest roof': CANOPY}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
