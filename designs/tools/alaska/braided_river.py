"""braided-river: Braided River, a spare of Alaska. A wide valley seen from straight above, as from a small plane. A river
of melted ice comes down it in one long curve, in many strands of silver and milky turquoise that part, cross and join
again round leaf-shaped bars of pale gravel. On one side is deep spruce forest, on the other moss, gold and russet
tundra with a few spruces and their shadows.

The story, once a loop: slow glints go down the strands. A wide cloud's shadow slides over the valley, then a smaller
one, and the colours dim and glow again behind them. Between the two a little floatplane crosses, its shadow beside it.
As the second cloud leaves, one long line of silver light runs down the main strand from end to end.

How the river is drawn. Its middle is one curve, and its strands are given along and across that curve, (u, t): so they
all bend together, as water does, and can only part and join at narrow angles. The bars are what is left between them.

How it is kept calm. A shadow moves by whole pixels with its shape unchanged and an edge 9 px wide, so each pixel dims
once and brightens once. The plane's shadow runs on its own track beside the plane. On the face the forest fills the top
and the clouds' shadows fade out before they reach it."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alaska_kit as ak  # noqa: E402
from alaska_kit import N, ease, mix, noise, tone, vnoise  # noqa: E402

SLUG = 'braided-river'
META = {"title": "Braided River", "category": "nature",
        "description": "From a small plane, a silver river braids across its gravel valley as cloud shadows slide "
                       "over the forest and the summer tundra. #alaska #river #pixelart"}
ak.register_ramps({
    'ak_braid_water': ak.make_ramp(['#2C7C94', '#4CA8B4', '#84CCCC', '#BCE4E0', '#F0FCF8']),
    'ak_braid_gravel': ak.make_ramp(['#7C7468', '#A49A88', '#C8BCA4', '#E2D6BC', '#F6EED8']),
    'ak_braid_moss': ak.make_ramp(['#2C4830', '#4C6C34', '#7C9038', '#AEB44C', '#D8D47C']),
    'ak_braid_gold': ak.make_ramp(['#7C5424', '#B07C28', '#DCA838', '#F0CC60', '#FCE89C']),
    'ak_braid_russet': ak.make_ramp(['#54282C', '#86402C', '#B45E34', '#D68A4C', '#ECB878']),
    'ak_braid_forest': ak.make_ramp(['#0A2028', '#10302E', '#1A4438', '#2C5C40', '#5C8448'])})

# The river's middle, upstream to downstream, and half its valley's width along the way.
MIDDLE = {True: [(72, -12), (58, 3), (42, 15), (30, 27), (26, 39), (17, 51), (2, 60), (-14, 68)],
          False: [(72, -16), (65, 2), (65, 21), (55.5, 39), (36, 46), (17, 48), (2, 54), (-14, 66)]}
HALF = {True: [(0, 13), (0.35, 18), (0.6, 18), (1, 17)], False: [(0, 5), (0.22, 6), (0.45, 13), (0.65, 14), (1, 14)]}

# The strands: (along, across, width). Across is -1 at the forest's bank and 1 at the tundra's.
STRANDS = [
    [(0.0, 0.1, 5), (0.14, -0.25, 5), (0.27, -0.3, 4.5), (0.4, 0.15, 5.5), (0.52, 0.35, 6), (0.64, 0.0, 5.5), (0.76, -0.35, 5), (0.88, -0.2, 5.5), (1, 0.2, 6)],
    [(0.04, 0.1, 3.5), (0.16, 0.5, 4), (0.28, 0.62, 3.5), (0.4, 0.45, 3.5), (0.48, 0.3, 4)],
    [(0.54, 0.35, 3.5), (0.66, 0.62, 4), (0.78, 0.5, 4), (0.9, 0.15, 4), (1, 0.15, 4)],
    [(0.16, -0.25, 2.2), (0.27, -0.7, 2.4), (0.4, -0.62, 2.6), (0.52, -0.5, 3), (0.64, -0.6, 2.6), (0.75, -0.4, 2.6)],
    [(0.28, -0.3, 1.5), (0.38, -0.3, 1.6), (0.46, -0.58, 1.6)],
    [(0.2, 0.55, 1.4), (0.31, 0.92, 1.6), (0.43, 0.84, 1.5), (0.55, 0.92, 1.6), (0.66, 0.68, 1.6)],
    [(0.5, -0.55, 1.5), (0.6, -0.92, 1.6), (0.72, -0.88, 1.5), (0.85, -0.7, 1.8), (1, -0.75, 2)],
    [(0.18, -0.1, 1.4), (0.27, 0.2, 1.5), (0.36, 0.5, 1.4)],
    [(0.5, -0.45, 1.5), (0.57, -0.15, 1.6), (0.64, 0.0, 1.8)],
    [(0.68, 0.0, 1.4), (0.77, 0.15, 1.5), (0.86, 0.15, 1.6)],
    [(0.72, 0.6, 1.5), (0.82, 0.88, 1.6), (0.93, 0.8, 1.8), (1, 0.7, 2)],
    [(0.0, -0.6, 1.5), (0.1, -0.75, 1.6), (0.2, -0.45, 1.6)],
]


def between(table, u):
    """A value from [(u, value), ...], straight between its entries."""
    for (a, p), (b, q) in zip(table, table[1:]):
        if u <= b:
            return p + (q - p) * max(0, u - a) / (b - a)
    return table[-1][1]


def river(art):
    """The valley: (u, t, px from its middle) of every pixel, and each strand as points (x, y, width, px run so far)."""
    way = ak.curve(MIDDLE[art], 40)
    last = len(way) - 1
    side = []
    for i in range(last + 1):
        (a, b), (c, d) = way[max(0, i - 6)], way[min(last, i + 6)]
        n = math.hypot(c - a, d - b)
        side.append(((d - b) / n, -(c - a) / n))
    where = {}
    for y in range(N):
        for x in range(N):
            i = min(range(last + 1), key=lambda i: (way[i][0] - x) ** 2 + (way[i][1] - y) ** 2)
            off = (x - way[i][0]) * side[i][0] + (y - way[i][1]) * side[i][1]
            where[(x, y)] = (i / last, off / between(HALF[art], i / last), off)
    strands = []
    for s in STRANDS:
        pts, run = [], 0.0
        for (u, t), (_, w) in zip(ak.curve([p[:2] for p in s], 60), ak.curve([p[1:] for p in s], 60)):
            i = min(last, round(u * last))
            h = between(HALF[art], u)
            p = (way[i][0] + side[i][0] * t * h, way[i][1] + side[i][1] * t * h)
            run += math.dist(p, pts[-1][:2]) if pts else 0
            pts.append((*p, w * min(1, 0.45 + h / 26), run))
        strands.append(pts)
    return where, strands


# ---- the land, lit from the upper left

def forest(x, y, quiet):
    """Spruce tops from above: each pixel belongs to its nearest tree, lit on its upper left. quiet: 0..1, how even."""
    best = None
    for j in range(y // 2 - 2, y // 2 + 3):
        for i in range(x // 3 - 2, x // 3 + 3):
            cx = 3 * i + 1.5 * (j % 2) + 1.2 * noise(i, j, 41)
            cy = 2 * j + 0.9 * noise(i, j, 42)
            d = math.hypot(x - cx, y - cy)
            if best is None or d < best[0]:
                best = d, x - cx + y - cy, noise(i, j, 43)
    d, slope, tree = best
    s = 3.6 + 1.6 * (vnoise(x, y, (13, 8), 44) - 0.5) + (1 - 0.6 * quiet) * (1.5 * (tree - 0.5) - 1.1 * max(-1, min(1, slope / 1.6)))
    return tone('ak_braid_forest', s)


def tundra(x, y):
    """Moss, gold and russet in wide drifts that lean with the valley, each with lighter and darker heath in it."""
    along, across = (x - y) * 0.7, (x + y) * 0.7
    fray = 0.2 * (vnoise(along, across, 2.6, 52) - 0.5)
    red, gold = vnoise(along + 40, across, (11, 6), 51) + fray, vnoise(along, across + 30, (9, 5), 54) + fray
    ramp = 'ak_braid_russet' if red > 0.62 else 'ak_braid_gold' if gold > 0.6 else 'ak_braid_moss'
    return tone(ramp, 4.4 + round(4 * vnoise(along, across, (4, 2.4), 53)) * 0.8)


def tree(f, x, y, big):
    """One spruce on open ground, 2-3 px across, and its shadow to the lower right."""
    for i, j in [(1, 2), (2, 2), (3, 3)] if big else [(1, 1), (2, 2)]:
        p = (x + i, y + j)
        if p in f:
            f[p] = mix(f[p], '#1C3040', 0.62)
    crown = {(0, 0): 4.6, (1, 0): 3.0, (0, 1): 3.0, (1, 1): 1.0}
    for (i, j), s in ({**crown, (0, -1): 5.4} if big else {(0, 0): 4.2, (0, 1): 1.4, (1, 0): 2.2}).items():
        if (x + i, y + j) in f:
            f[(x + i, y + j)] = tone('ak_braid_forest', s)


TREES = {True: [(53, 31, 1), (56, 33, 0), (61, 35, 1), (47, 45, 1), (50, 48, 0), (60, 47, 1), (62, 50, 0), (41, 56, 1), (39, 60, 0),
                (50, 59, 1), (53, 61, 0)],
         False: [(61, 56, 1), (51, 60, 1), (46, 62, 0), (38, 61, 0)]}
# A creek of clear dark water, down from the tundra to the river: art only, where there is room for it.
CREEK = [(67, 43), (60, 43), (56, 47), (55, 53), (49, 55), (45, 52), (38, 51)]


def behind(art):
    """All that keeps still: the picture, its water (px inside the water's edge), and the strands."""
    where, strands = river(art)
    water, silver = {}, {}                      # pixel: how far inside the water's edge, in px; and if a main strand's
    for n, pts in enumerate(strands):
        for px, py, w, _ in pts:
            r = math.ceil(w / 2 + 1)
            for y in range(round(py) - r, round(py) + r + 1):
                for x in range(round(px) - r, round(px) + r + 1):
                    d = w / 2 - math.hypot(x - px, y - py)
                    if d >= -0.08 and 0 <= x < N and 0 <= y < N:
                        water[(x, y)] = max(water.get((x, y), 0), d)
                        silver[(x, y)] = silver.get((x, y), False) or n < 3
    near = {}                                   # dry pixel: px to the nearest water
    for y in range(N):
        for x in range(N):
            if (x, y) not in water:
                near[(x, y)] = min((math.hypot(i, j) for i in range(-7, 8) for j in range(-7, 8) if (x + i, y + j) in water), default=9)
    f, belt, woods = {}, set(), set()
    for (x, y), (u, t, off) in where.items():
        rough = 0.5 * (vnoise(x, y, 7, 21) - 0.5)
        wide = between(HALF[art], u)
        out = abs(off) - wide + 2.6 * rough     # px beyond the gravel's edge
        if t > 0:
            out += 2 * (vnoise(x, y, 2.4, 30) - 0.5)
        if (x, y) in water:
            s = (6.0 if silver[(x, y)] else 4.4) + 3.2 * (vnoise(u * 60, off, (9, 2.2), 22) - 0.35) + 0.6 * min(2.5, water[(x, y)])
            if (x - 1, y - 1) not in water and (x, y - 1) not in water:
                s -= 2.6                           # the bank's shadow
            f[(x, y)] = tone('ak_braid_water', s)
        elif near[(x, y)] < 1.5 or (out < 0 and (t > -0.75 or near[(x, y)] < 2.3)):
            s = 6.8 + 3.4 * (vnoise(u * 60, off, (8, 1.8), 23) - 0.5)
            if near[(x, y)] < 1.2:
                s -= 1.6 if (x + 1, y) in water or (x, y + 1) in water else -0.8
            f[(x, y)] = tone('ak_braid_gravel', s)
            if near[(x, y)] >= 2.2 and vnoise(x, y, 4, 24) > 0.5:
                f[(x, y)] = tone('ak_braid_moss', 7 - near[(x, y)] * 0.4)
        elif t < 0:
            f[(x, y)] = forest(x, y, 0 if art else 1 - ease(max(10 - x, x - 54, y - 25) / 5))
            (belt if out < 0.8 + 3.4 * vnoise(x, y, 3.2, 26) + 1.5 * vnoise(x, y, 1.6, 29) else woods).add((x, y))
        else:
            f[(x, y)] = tundra(x, y)
    for _ in range(3):                          # a lone pixel goes with those round it
        for x, y in sorted(belt | woods):
            around = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]
            for own, other in ((belt, woods), (woods, belt)):
                if (x, y) in own and sum(p in other for p in around) >= 3:
                    own.remove((x, y))
                    other.add((x, y))
                    break
    for x, y in belt:                           # willow and grass along the trees
        ramp = 'ak_braid_gold' if vnoise(x, y, (6, 4), 31) > 0.66 else 'ak_braid_moss'
        f[(x, y)] = tone(ramp, 3.6 + round(4 * vnoise(x, y, (3, 2.2), 27)) * 0.8)
    for x, y in ak.thick(ak.curve(CREEK, 8), 0, 1.3):
        if art and (x, y) in f and (x, y) not in water:
            f[(x, y)] = tone('ak_braid_water', 0.6 + 2.4 * vnoise(x, y, 2.5, 28))
    for x, y, big in TREES[art]:
        tree(f, x, y, big)
    return f, water, strands


# ---- what moves

# Each cloud: first frame, the row of its middle, how fast that sinks, and the rounds it is heaped from (x, y, radius).
BIG = [(-10, 2, 14), (0, -3, 17), (10, 3, 15)]
SMALL = [(-5, 2, 10), (4, -1, 12)]
CLOUDS = {True: [(2, 34, 0.3, BIG), (18, 17, 0.5, SMALL)], False: [(2, 45, 0.3, BIG), (18, 45, 0.2, SMALL)]}
PACE, EDGE = 5, 9           # px a frame, and px from full shade to none
PLANE = {True: 50, False: 50}           # the row it comes in at, on the left
FLIGHT = 15                 # its first frame: it flies in the sun between the two shadows, as fast as they go
AIRCRAFT = [".aa.....",
            "..aaa...",
            "a..aaccn",
            "cccccbb.",
            "..bbb...",
            ".bb....."]
PAINT = {'a': '#E84C2C', 'b': '#B02C30', 'c': '#FFF4DC', 'n': '#5C2030'}
SILVER = (38, 17, 30)       # first frame, px a frame, px from its head to its end


def shade(k, art):
    """How deep in a cloud's shadow each pixel is, 0..1. Each shadow keeps its shape and moves by whole pixels."""
    out = {}
    for start, row, sink, rounds in CLOUDS[art]:
        wide, high = max(abs(x) + r for x, _, r in rounds), max(abs(y) + r for _, y, r in rounds)
        cx, cy = -wide + PACE * (k - start), row + round(sink * (k - start))
        if k < start or cx - wide > N:
            continue
        for y in range(max(0, cy - high), min(N, cy + high + 1)):
            for x in range(max(0, cx - wide), min(N, cx + wide + 1)):
                deep = [r - math.hypot(x - cx - i, y - cy - j) for i, j, r in rounds]
                a = 3 * math.log(sum(math.exp(d / 3) for d in deep)) / EDGE      # the deepest, with no crease between two
                if not art:                     # it fades before it reaches the forest behind the clock
                    a = min(a, math.hypot(max(0, 10 - x, x - 54), max(0, y - 28)) / 8)
                a = round(5 * ease(a)) / 5
                if a > 0:
                    out[(x, y)] = max(a, out.get((x, y), 0))
    return out


_STILL = {}


def frame(k, art):
    if art not in _STILL:
        _STILL[art] = behind(art)
    still, water, strands = _STILL[art]
    f, worth = dict(still), {}
    dim = shade(k, art)
    for p, a in dim.items():
        red, green, blue = ak.rgb(f[p])
        f[p] = mix(f[p], ak.hexc((round(red * 0.54), round(green * 0.6), round(blue * 0.72))), a)
    at = k - FLIGHT
    plane = (-7 + PACE * at, PLANE[art] - at) if 0 <= at < 15 else None
    light = {}
    for n, pts in enumerate(strands):
        gap = 36 if n < 4 else 24                # each glint takes the next one's place in a loop
        for x, y, w, run in pts:
            p = (round(x), round(y))
            if p not in water or (not art and ak.near_calm(*p)):
                continue
            away = (run - (2 if n < 4 else 1) * gap * k / ak.FRAMES + 17 * n) % gap
            a = 0.75 * max(0, 1 - abs(away - 3) / 3) * (1 - dim.get(p, 0))
            if plane:                           # no glint near the plane, or the two would blink
                a *= ease((math.dist(p, (plane[0] + 5, plane[1] + 6)) - 9) / 9)
            light[p] = max(a, light.get(p, 0))
            behind_head = SILVER[1] * (k - SILVER[0]) - run
            if n == 0 and 0 <= behind_head < SILVER[2]:
                glow = math.sin(math.pi * behind_head / SILVER[2])
                for q in (p, (p[0] + 1, p[1])):
                    if q in water and (art or not ak.near_calm(*q)):
                        light[q] = max(light.get(q, 0), glow)
    for p, a in light.items():
        f[p] = mix(f[p], '#FFFFFF', a)
    if plane:
        x, y = plane
        for (i, j), c in ak.sprite(AIRCRAFT, PAINT).items():
            p = (x + i + 3, y + j + 7)
            if p in f and p not in ak.sprite(AIRCRAFT, PAINT, x, y):
                f[p] = mix(f[p], '#1C3450', 0.5)
        ak.place(f, worth, AIRCRAFT, PAINT, x, y, head='abcn')
    return f, worth


KEYS = [0, 8, 16, 22, 28, 34, 40, 44]

if __name__ == '__main__':
    problems, code = ak.build(SLUG, frame, META, text='light')
    ak.review(SLUG, KEYS)
    ak.finish(problems, code)
