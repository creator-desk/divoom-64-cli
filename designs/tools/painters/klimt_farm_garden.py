"""klimt-farm-garden: Farm Garden with Sunflowers, the seventh picture of Artists III: Summer Light.

After Gustav Klimt, Farm Garden with Sunflowers (1907), drawn by us from the painting's
composition: never copied, traced or sampled.

The picture. A wall of plants from edge to edge, with no sky and no horizon. Tall sunflowers stand
on leafy stems up the right side and across the top: a few big heads of unlike size, height and
tilt, one of them nodding and side-on. Below them lies a carpet of smaller flowers, each kind
in a loose cluster of its own: vermilion, white, pink, violet, blue and orange. It is flat and
jewelled, as his mosaics are. Value keeps the order: the gold heads are the brightest, the carpet
is in the middle, and the leaves are dark, with calm patches of big leaf between the groups.

Face and art. The art version is the whole dense garden. On the face the clock and the date stand
on a calm, deep green bank of leaves, two tall sunflowers frame them in the side columns, and the
other heads and the carpet lie below row 28.

The loop, 48 frames at 200 ms, on a shared three-frame beat (two frames that may change and one
that holds), so that nothing turns there and back within 0.6 s. A pale blue butterfly sits on a
flower; it closes and opens its wings slowly twice, lifts off and leaves, and the garden is still.
A breath of wind leans the tall heads by a pixel in turn, and the butterfly flutters in and
settles again. A slow warmth of sunlight passes over the gold. The story is told from the still
garden and turned by START frames, so that frame 0 shows the butterfly at rest.
"""
import functools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, mix, pt, near_calm, ease  # noqa: E402

SLUG = 'klimt-farm-garden'
FRAMES, SPEED = 48, 200
START = 15                                  # the story's frame that the loop begins on
MOMENTS = (0, 4, 10, 21, 23, 33, 40, 44)    # wings open, closed, open, lifting off, leaving, still, wind, arriving
META = {"title": "Farm Garden with Sunflowers", "category": "creative",
        "description": "After Gustav Klimt, Farm Garden with Sunflowers (1907). A breath of wind leans the tall "
                       "sunflowers, and a pale blue butterfly settles on a flower, opens and closes its wings and "
                       "lifts off. #klimt #sunflowers #pixelart"}

pk.register_ramps({
    'pt_farm_gold': pk.make_ramp(['#6A2C08', '#B45C08', '#EC9A10', '#FFCC20', '#FFEC70']),
    'pt_farm_amber': pk.make_ramp(['#4C1C08', '#943C08', '#D06A0C', '#F09420', '#FFC050']),
    'pt_farm_seed': pk.make_ramp(['#1C0C0A', '#3A1C10', '#5C3414', '#86601C', '#B8943C']),
    'pt_farm_leaf': pk.make_ramp(['#06180F', '#0F3619', '#206028', '#489034', '#94BC4C']),
    'pt_farm_teal': pk.make_ramp(['#061C1C', '#0C3A34', '#186050', '#348C6C', '#7CBC94']),
    'pt_farm_olive': pk.make_ramp(['#10200A', '#26400F', '#4A6416', '#7C9028', '#B8C050']),
})
GOLD, AMBER, SEED, LEAF, TEAL, OLIVE = ('pt_farm_' + s for s in ('gold', 'amber', 'seed', 'leaf', 'teal', 'olive'))
TAU = 2 * math.pi
ROUND = ((-1, 0), (1, 0), (0, -1), (0, 1))


# ---- a layer is {(x, y): (ramp, step)} or {(x, y): (colour, None)}; sunlight adds to the gold's step

def over(below, *layers, shade=1.5):
    """Lay plants over one another. Each darkens the leaves it touches, so that it stands clear."""
    for layer in layers:
        near = {(x + i, y + j) for x, y in layer for i, j in ROUND} - set(layer)
        for q in near & set(below):
            ramp, t = below[q]
            if t is not None:
                below[q] = (ramp, max(0.4, t - shade))
            else:
                below[q] = (mix(ramp, '#0E2418', 0.3), None)
        below.update(layer)


def tidy(px):
    """Drop the crumbs: pixels that touch no other of their layer along a side."""
    return {(x, y): v for (x, y), v in px.items() if any((x + i, y + j) in px for i, j in ROUND)}


def wrap(a):
    return (a + math.pi) % TAU - math.pi


def bloom(cx, cy, r, heart, seed, count=11, squash=1.0, turn=0.0, look=(0, 0), sag=0.14):
    """A sunflower head. squash and turn: how far, and which way, it is turned from us. look: how
    far its heart sits off its middle. sag: how much longer its lower petals hang than its upper."""
    out, box = {}, math.ceil(r * 1.3) + 1
    petals = []
    for layer in (1, 0):        # the front ring first: it hides the one behind
        for i in range(count):
            at = (i + 0.5 * layer + 0.55 * (noise(i, layer, seed) - 0.5)) * TAU / count + seed
            length = r * (0.80 + 0.30 * noise(i, layer + 4, seed) + sag * math.sin(at + turn)) * (0.97 if layer else 1.0)
            petals.append((at, length, 1.05 + 0.055 * r, 0.7 * (noise(i, 9, seed) - 0.5), noise(i, layer + 7, seed), layer))
    petals = [p for p in petals if p[5] == 0] + [p for p in petals if p[5] == 1]
    ct, st = math.cos(turn), math.sin(turn)
    for y in range(math.floor(cy) - box, math.ceil(cy) + box + 1):
        for x in range(math.floor(cx) - box, math.ceil(cx) + box + 1):
            dx, dy = x - cx, y - cy
            hx, hy = dx - look[0], dy - look[1]
            a, b = hx * ct + hy * st, (-hx * st + hy * ct) / squash
            rho = math.hypot(a, b) / heart
            if rho <= 1:
                out[(x, y)] = seeds(x, y, rho, hx + hy, seed)
                continue
            a, b = dx * ct + dy * st, (-dx * st + dy * ct) / squash
            rho, theta = math.hypot(a, b), math.atan2(b, a)
            for at, length, wide, bend, tone, back in petals:
                d = wrap(theta - at - bend * (rho - heart) / 9)
                u = (rho - heart + 1) / (length - heart + 1)
                if abs(d) > 1.2 or not 0 <= u <= 1:
                    continue
                w = wide * min(1.0, 0.7 + u) * min(1.0, 1.9 * (1 - u) + 0.2)
                side = rho * math.sin(d) / w
                if abs(side) > 1:
                    continue
                t = (4.2 if back else 7.0) + 1.5 * tone - (2.5 if side > 0.4 else 0) - (1.8 if u < 0.25 else 0)
                out[(x, y)] = (AMBER if back else GOLD, max(2.5, t))
                break
    return tidy(out)


def seeds(x, y, rho, lit, seed):
    """A heart: an olive ring with a few ochre seeds round a dark brown middle."""
    grain = noise(x, y, seed + 20)
    if rho > 0.62:
        return (SEED, 3.6 + 2.6 * grain - 0.22 * lit)
    return (SEED, 4.2 if grain > 0.86 else 1.3 + 1.6 * grain)


def nodding(cx, cy, r, way, seed, heart=0.36, squash=0.52):
    """A head that nods, seen from its side: it faces `way` (radians), so that its ring is narrow, its
    heart lies towards the way it faces, and its green cup shows behind."""
    ux, uy = math.cos(way), math.sin(way)
    out = {}
    for y in range(math.floor(cy - r), math.ceil(cy + r) + 1):
        for x in range(math.floor(cx - r), math.ceil(cx + r) + 1):
            s, t = (x - cx) * ux + (y - cy) * uy, -(x - cx) * uy + (y - cy) * ux
            if -r * 0.78 + 0.10 * t * t <= s <= 0 and abs(t) <= r * 0.62:
                out[(x, y)] = (LEAF, 6.4 - 0.35 * (x - cx) - 0.2 * (y - cy))
    out.update(bloom(cx, cy, r, r * heart, seed, 9, squash, way + math.pi / 2, (ux * 0.9, uy * 0.9), 0.1))
    return tidy(out)


def stem(points, t=6.0, ramp=LEAF, wide=2):
    """A stem along a curve, lit on its left."""
    out = {}
    for x, y in pk.curve(points, 24):
        for i in range(wide):
            out[(math.floor(x + 0.5) + i, math.floor(y + 0.5))] = (ramp, t - 2.2 * i)
    return out


def leaf(x0, y0, way, length, wide, t=4.2, ramp=LEAF, bend=0.0, soft=1.0):
    """A heart-shaped leaf from its stalk at (x0, y0), pointing `way` (degrees, 90 down): a light half,
    a dark half and a pale rib. soft: how strong its drawing is."""
    out, a = {}, math.radians(way)
    ux, uy = math.cos(a), math.sin(a)
    for y in range(-6, N + 6):
        for x in range(-8, N + 8):
            s = ((x - x0) * ux + (y - y0) * uy) / length
            if not -0.2 <= s <= 1:
                continue
            off = -(x - x0) * uy + (y - y0) * ux - bend * math.sin(math.pi * max(0.0, s))
            lobes = math.sqrt(min(1.0, (s + 0.2) / 0.36))
            w = wide * lobes * (1 - max(0.0, s)) ** 0.72 + 0.35
            if s < 0 and abs(off) < -s * length * 0.9:      # the notch at the stalk
                continue
            if abs(off) > w:
                continue
            up = -off if ux >= 0 else off                   # the half that faces the light
            if abs(off) < 0.5 and 0 <= s < 0.86:
                d = 2.0
            elif up > 0:
                d = 0.9 - 1.2 * (up > w - 1.0)
            else:
                d = -0.9
            out[(x, y)] = (ramp, t + d * soft)
    return out


# ---- the carpet's flowers, by kind: h light, m middle, d dark, e the eye (always off the middle)

SHAPES = {
    'poppy': ['..hhm..', '.hhhhm.', 'hhmeemm', 'hmmeemd', '.mmmmd.', '..mdd..'],
    'dahlia': ['.hhm..', 'hmhmm.', 'hhmemd', 'mmeemd', '.mmdd.', '..dd..'],
    'daisy': ['..hh.h.', 'hh.hhh.', 'hhmeehh', '.hheemh', 'hhm.hh.', '.h.hhm.', '...mm..'],
    'aster': ['.hh.h.', 'hhmhhm', '.hmeem', 'hmhemh', 'mm.mm.', '..m.m.'],
    'bell': ['.hh.', 'hhmm', 'hmem', '.mmd'],
    'bud': ['hh.', 'hmm', '.md'],
}
KINDS = {
    'red': ('#FF7048', '#E03420', '#94181C', '#38101C'),
    'orange': ('#FFA848', '#EC6C18', '#A43C10', '#54200C'),
    'white': ('#F4F2E4', '#B8C4C8', '#7C94A0', '#E8A820'),
    'pink': ('#FFB0C4', '#E8688C', '#A0385C', '#FCE08C'),
    'violet': ('#B490EC', '#7C50C4', '#482C84', '#F0C860'),
    'blue': ('#80A8F8', '#3C64D0', '#22388C', '#E8ECF8'),
}


def flower(shape, kind, x, y, flip=False):
    """One flower of the carpet, its top left at (x, y)."""
    rows = SHAPES[shape]
    rows = [r[::-1] for r in rows] if flip else rows
    return {q: (c, None) for q, c in pk.sprite(rows, dict(zip('hmde', KINDS[kind])), x, y).items()}


def dabs(spots):
    """Filler: tiny blossoms, three pixels and a shade, in a flower's middle and dark tones."""
    out = {}
    for x, y, kind in spots:
        _, m, d, _ = KINDS[kind]
        out.update({(x, y): (m, None), (x + 1, y): (m, None), (x, y + 1): (m, None), (x + 1, y + 1): (d, None)})
    return out


# ---- the two gardens

def bank(art):
    """The ground: deep green foliage in close tones, as flat dabs that stand upright."""
    out = {}
    for y in range(N):
        for x in range(N):
            v = noise((x + y // 5) // 3, (y + 2 * (x // 3)) // 5, 3)
            calm = 1.0 if art else ease((y - 27) / 8)
            ramp = (LEAF, TEAL, OLIVE)[int(2.99 * noise(x // 9, (y + x // 3) // 9, 8))] if calm > 0.15 + 0.7 * noise(x // 3, y // 4, 9) else LEAF
            out[(x, y)] = (ramp, 2.1 + (0.7 + 0.9 * calm) * (v - 0.4))
    # the carpet's own foliage: short blades in drifts, a step lighter than the ground
    for y in range(40 if art else 45, N):
        for x in range(N):
            if noise(x, y // 4, 12) > (0.60 if x % 2 else 0.75) and noise(x // 7, y // 7, 13) > 0.3:
                out[(x, y)] = ((LEAF, OLIVE)[noise(x // 5, y // 6, 14) > 0.6], 3.9)
    return out


# each head: its name, the beat its lean begins on, how it is drawn, its stem's points from the ground up
def heads(art):
    if art:
        return [
            ('f', 3, lambda d: bloom(59 + d, 5, 6.4, 2.5, 4, 9, 0.86, 0.9, (0.4, -0.4)), lambda d: [(61, 66), (61, 30), (60 + d, 8)]),
            ('b', 1, lambda d: bloom(20 + d, 10, 8.2, 3.2, 2, 10, 0.80, -0.6, (-0.9, 0.6)), lambda d: [(25, 66), (25, 40), (22, 24), (20 + d, 12)]),
            ('e', 0, lambda d: nodding(6 + d, 21, 8.4, 2.2, 5), lambda d: [(13, 66), (14, 36), (14, 22), (12 + d, 16), (8 + d, 17)]),
            ('a', 2, lambda d: bloom(42 + d, 15, 11.0, 4.6, 9, 12, 0.93, 0.5, (-1.0, 0.8)), lambda d: [(45, 66), (46, 40), (43 + d, 18)]),
            ('c', 4, lambda d: bloom(55 + d, 35, 8.6, 3.5, 7, 10, 0.78, 2.2, (-0.6, 0.9)), lambda d: [(57, 66), (58, 50), (56 + d, 38)]),
        ]
    return [
        ('l', 0, lambda d: bloom(3 + d, 12, 7.4, 2.8, 3, 9, 0.74, 1.5, (0.2, 0.5)), lambda d: [(5, 66), (6, 36), (4 + d, 15)]),
        ('r', 3, lambda d: bloom(60 + d, 19, 7.6, 2.9, 5, 9, 0.70, 1.75, (-0.4, 0.4)), lambda d: [(57, 66), (58, 40), (60 + d, 22)]),
        ('a', 2, lambda d: bloom(43 + d, 40, 10.2, 4.2, 6, 12, 0.92, 0.5, (-1.0, 0.8)), lambda d: [(45, 68), (45, 54), (43 + d, 43)]),
        ('s', 1, lambda d: bloom(11 + d, 36, 6.6, 2.5, 12, 9, 0.82, -0.7, (0.6, 0.5)), lambda d: [(14, 66), (14, 50), (11 + d, 39)]),
    ]


LEAVES = {
    True: [(30, 2, 60, 13, 5.5, 4.0, TEAL), (3, 3, 70, 12, 5.5, 4.2, LEAF), (51, 2, 100, 10, 4, 4.0, OLIVE),
           (25, 24, 150, 13, 6, 4.6, LEAF), (27, 19, 40, 14, 6, 4.8, TEAL), (45, 28, 165, 14, 6, 4.4, LEAF),
           (14, 31, 130, 12, 5.5, 4.2, TEAL), (61, 14, 130, 13, 5.5, 4.4, LEAF), (25, 34, 70, 13, 6.5, 4.2, LEAF), (46, 33, 80, 13, 5.5, 4.2, TEAL),
           (58, 46, 140, 11, 5, 4.4, LEAF)],
    False: [(12, 0, 40, 15, 6, 2.3, LEAF, 0, .35), (30, -2, 80, 14, 6, 2.4, LEAF, 0, .35), (52, 1, 130, 15, 6, 2.3, LEAF, 0, .35),
            (14, 14, 20, 15, 6, 2.5, LEAF, 0, .35), (50, 15, 160, 16, 6, 2.4, LEAF, 0, .35), (22, 20, 70, 14, 6, 2.6, LEAF, 0, .4),
            (6, 20, 80, 10, 4, 4.2, TEAL), (59, 28, 125, 12, 5, 4.4, LEAF), (31, 31, 133, 17, 6.5, 4.2, TEAL), (46, 53, 150, 12, 5.5, 4.2, LEAF)],
}
CARPET = {
    True: [('poppy', 'red', 1, 35), ('poppy', 'red', 8, 39, 1), ('dahlia', 'red', 1, 43), ('bell', 'red', 14, 44), ('bell', 'red', 7, 46, 1),
           ('daisy', 'white', 27, 45), ('daisy', 'white', 33, 49, 1), ('aster', 'white', 26, 53), ('bell', 'white', 34, 57),
           ('dahlia', 'pink', 18, 39), ('aster', 'pink', 13, 51), ('dahlia', 'pink', 19, 49, 1), ('bell', 'pink', 19, 56), ('bell', 'pink', 13, 58),
           ('aster', 'violet', 46, 47), ('aster', 'violet', 51, 51, 1), ('bell', 'violet', 45, 54), ('dahlia', 'violet', 50, 58),
           ('bell', 'blue', 59, 47), ('bell', 'blue', 58, 55), ('dahlia', 'blue', 57, 60),
           ('dahlia', 'orange', 1, 52), ('dahlia', 'orange', 7, 56, 1), ('bell', 'orange', 1, 59),
           ('poppy', 'red', 37, 58), ('bell', 'orange', 29, 60), ('bell', 'pink', 40, 42), ('bell', 'pink', 36, 39, 1)],
    False: [('poppy', 'red', 1, 43), ('poppy', 'red', 9, 48, 1), ('bell', 'red', 3, 50), ('daisy', 'white', 26, 49), ('daisy', 'white', 32, 54, 1),
            ('bell', 'white', 27, 57), ('dahlia', 'pink', 23, 43), ('aster', 'pink', 17, 49), ('dahlia', 'pink', 19, 56), ('bell', 'pink', 14, 54),
            ('aster', 'violet', 50, 48), ('aster', 'violet', 55, 52, 1), ('bell', 'violet', 48, 56), ('dahlia', 'violet', 53, 59),
            ('dahlia', 'orange', 1, 55), ('dahlia', 'orange', 7, 58, 1), ('poppy', 'red', 39, 58), ('bell', 'blue', 60, 45), ('bell', 'blue', 60, 58)],
}
DABS = {
    True: [(13, 48, 'red'), (24, 51, 'pink'), (43, 51, 'violet'), (56, 49, 'blue'), (55, 57, 'blue'), (8, 53, 'orange'), (15, 62, 'orange'),
           (24, 57, 'white'), (45, 61, 'red')],
    False: [(8, 54, 'orange'), (14, 46, 'red'), (57, 48, 'violet'), (47, 53, 'violet'), (56, 58, 'blue'), (14, 60, 'orange'), (27, 62, 'pink'), (46, 61, 'red')],
}


@functools.lru_cache(None)
def garden(art, lean):
    """The garden with the heads named in `lean` a pixel to the right."""
    px = bank(art)
    if not art:
        over(px, *[leaf(*spec) for spec in LEAVES[art][:6]], shade=0.5)
    plants = heads(art)
    split = 8
    over(px, *[leaf(*spec) for spec in LEAVES[art][0 if art else 6:split]])
    over(px, *[stem(way(1 if name in lean else 0)) for name, _, _, way in plants], shade=1.0)
    over(px, *[leaf(*spec) for spec in LEAVES[art][split:]])
    over(px, *[draw(1 if name in lean else 0) for name, _, draw, _ in plants], shade=2.0)
    over(px, dabs(DABS[art]), shade=0.6)
    over(px, *[flower(*spec) for spec in CARPET[art]])
    return px


# ---- the butterfly: w near white, b pale blue, l the hind wings, d their edge, k the body

WINGS = {
    'open': ['.dww......',
             'dwwwb...ww',
             'dwwwwb.wwd',
             '.dwwwkwwwd',
             '..dbbkbbd.',
             '..llkkll..',
             '.dlldk.ld.',
             '..dd......'],
    'half': ['..w....w..',
             '.dww..wwd.',
             '.dwwb.wwd.',
             '..dwbkwb..',
             '...lbkbd..',
             '...llkl...',
             '....dk....'],
    'shut': ['.k....dwd.',
             '..k.dwwwd.',
             '...kwwwwd.',
             '...kwwbd..',
             '...kkbbd..',
             '....kllld.',
             '.....dld..'],
}
BLUES = {'w': '#E8F6FF', 'b': '#A8D4F8', 'l': '#74B0EC', 'd': '#3C68B4', 'k': '#241C34'}
# where its sprite's top left is: the flight in, the flower, the flight out, a place a step
FLIGHT = {
    True: ([(-9, 22), (-5, 25), (0, 28), (5, 27), (9, 29), (13, 28)], (16, 33), [(17, 28), (20, 23), (22, 17), (25, 11), (25, 4), (27, -3), (28, -9)]),
    False: ([(-9, 21), (-5, 25), (0, 28), (6, 28), (12, 30), (17, 32)], (21, 37), [(18, 32), (13, 28), (8, 30), (1, 28), (-4, 24), (-9, 20)]),
}
REST = ['open', 'open', 'half', 'shut', 'shut', 'half', 'open', 'open', 'half', 'shut', 'shut', 'half', 'open', 'open']
ARRIVE = 4      # the step (two a beat) it comes into the picture on


def butterfly(art, step):
    """Its pixels on a step of the story."""
    into, seat, away = FLIGHT[art]
    i = step - ARRIVE
    if i < 0 or i >= len(into) + len(REST) + len(away):
        return {}
    if i < len(into):
        (x, y), pose = into[i], ('half', 'open')[i % 2]
    elif i < len(into) + len(REST):
        (x, y), pose = seat, REST[i - len(into)]
    else:
        j = i - len(into) - len(REST)
        (x, y), pose = away[j], ('half', 'open')[j % 2]
    return pk.sprite(WINGS[pose], BLUES, x, y)


# ---- the loop

def warmth(x, y, step):
    """The sunlight on a place: a broad wave that crosses from the upper left."""
    front = -26 + 4.6 * (step - 5)
    return round(6 * math.exp(-((0.8 * x + 0.35 * y - front) / 17.0) ** 2)) / 6


def picture(k, art):
    s = (k + START) % FRAMES
    step = s // 3 * 2 + min(s % 3, 1)
    beat = step / 2
    lean = tuple(name for name, at, _, _ in heads(art) if at + 0.5 <= beat < at + 2.5)
    f = {}
    for (x, y), (c, t) in garden(art, lean).items():
        if 0 <= x < N and 0 <= y < N:
            if t is None:
                f[(x, y)] = c
            else:
                gain = {GOLD: 1.5, AMBER: 1.2}.get(c, 0)
                f[(x, y)] = pt(c, round(2 * (t + gain * warmth(x, y, step))) / 2)
    pk.lay(f, butterfly(art, step))
    return f


STILL = picture(0, False)


def frame(k, art):
    """Frame k. On the face nothing near the clock changes."""
    f = picture(k, art)
    if not art:
        f.update({q: c for q, c in STILL.items() if near_calm(*q)})
    return f


if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='dark', n=FRAMES, speed_ms=SPEED, keep=tuple(BLUES.values()))
    for version in ('face', 'art'):
        pk.key_frames(SLUG, MOMENTS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, (0, 23, 33))
    pk.finish(problems, code)
