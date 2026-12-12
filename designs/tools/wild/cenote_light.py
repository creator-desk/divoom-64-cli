"""cenote-light: Cenote, a design of Wild Places. Inside a great round limestone cavern, as in Yucatan: through a ragged
opening in its roof, fringed with bright jungle, one broad shaft of noon sun falls at a slant and lands on a pool of the
clearest turquoise. Where it enters the water it glows on down to pale rock on the bottom. Round it the cavern falls away
through warm umber and plum to a deep blue-green by the water. Long roots hang from the rim to the pool, ferns grow on the
ledges, a rough ladder leans at the right, and two swimmers float on their backs in the bright patch.

The story, 48 frames at 200 ms, once a loop: dust hangs in the shaft and nets of light slide over the rock by the water.
A leaf lets go of the rim, turns down through the light, lands on the pool and sends out a ring. One of the wheeling
swallows (three, two on the face) swoops to look, skims the water with a smaller ring, and climbs back to the others. A
thin cloud passes: the shaft dims and the turquoise deepens. Then the sun comes back, stronger for a moment, and the
whole pool glows.

How it is made. The rock is limestone blocks (facets()): uneven cells, each lit on the side that faces the shaft. Every
pixel has a resting step on a ramp and the steps the sun adds to it, so one number a frame, sun(k), drives the whole
cavern. Everything that moves by whole pixels changes on even frames only.

The swallows are always navy, so they keep to the lit shaft and the pool, at least 10 px from one another. On the face their
circle runs up behind the roof, so one shows at a time.

The face. The near vault of the roof hangs across the top, dark and even behind the clock and date; the opening lies in
the right column, and the shaft comes out from behind the vault and falls whole to the pool. Nothing above row 28 moves
but in that column."""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wild_kit as wk  # noqa: E402
from wild_kit import N, mix, noise, rgb, smoothstep, vnoise  # noqa: E402

SLUG = 'cenote-light'
FRAMES = 48
SPEED = 200
LAND, SKIM = 18, 26                       # the leaf touches the water, and the swallow skims it (even frames)
META = {"title": "Cenote", "category": "nature",
        "description": "A shaft of sun falls through the roof of a limestone cave onto a turquoise pool where two "
                       "swimmers float and swallows circle. #cenote #cave #pixelart"}

wk.register_ramps({
    # limestone in the cavern's shade and in its sun: plum, umber, ochre, cream
    'wp_cenote_rock': wk.make_ramp(['#1B1230', '#33203F', '#553248', '#80504C', '#B27C56', '#E2B474', '#FFEBB4'], 15),
    # the same rock low by the water, in the pool's blue-green light
    'wp_cenote_wet': wk.make_ramp(['#0C1A32', '#12304A', '#1A4C60', '#2C7478', '#58A490', '#A4D4AC', '#F2F8D0'], 15),
    # the pool: blue-green deeps to the clearest turquoise
    'wp_cenote_pool': wk.make_ramp(['#071C36', '#0A3650', '#0A5A70', '#0A8C96', '#16C0B8', '#68EAD0', '#DCFFE6'], 19),
    # jungle at the rim, with the sun through it
    'wp_cenote_leaf': wk.make_ramp(['#10302C', '#1C5A34', '#3C9038', '#86C83C', '#DCF078'], 11),
})

TEXT = ('#FFF2D2', '#7FE6D8')             # clock and date on the dark roof: warm cream and the pool's turquoise
ROOF = '#241834'                          # the vault behind them
SUN_PALE, SUN_GOLD, SUN_DIM = '#FFF8D8', '#FFE08C', '#D88C64'
ROOT = ('#54303A', '#B47C50')             # a root's dark and its light
WOOD = ('#5A3436', '#E0A868')


def arr(c):
    return np.array(rgb(c), float)


def lut(ramp, per=4):
    """A ramp's colours at quarter steps, as an array to look steps up in."""
    n = len(wk.paint_kit.RAMPS[ramp])
    return np.array([rgb(wk.shade(ramp, i / per)) for i in range((n - 1) * per + 1)], float)


def look(table, steps, per=4, to=2):
    """Colours at `steps`, held to half steps so that the rock keeps clean tones."""
    s = np.floor(steps * to + 0.5) / to
    return table[np.clip(s * per, 0, len(table) - 1).astype(int)]


YY, XX = np.mgrid[0:N, 0:N].astype(float)


# ---- the story's light

def sun(k):
    """The sun's strength at frame k: 1 at rest, down to 0.2 as the cloud passes, up to 1.22 as it clears."""
    k %= FRAMES
    if k < 5:
        k += FRAMES
    if k < 24 or k > 52:
        return 1.0
    if k < 35:
        return 1 - 0.8 * smoothstep((k - 24) / 10.0)
    return 0.2 + 1.02 * smoothstep((k - 35) / 10.0) if k < 45 else 1.22 - 0.22 * smoothstep((k - 45) / 7.0)


# ---- the two layouts

ART = dict(
    hole=[(21, -8), (22, 0), (25, 4), (23, 10), (28, 14), (34, 12), (39, 15), (45, 14), (50, 16), (57, 12), (56, 7),
          (61, 2), (60, -8)],
    top=(42.0, 8.0), sky=0, skim=43, ledges=((25, 4, 1), (32, 3, 2)), land=(24.0, 49.0), half=10.5,
    shore=lambda x: 38.2 + 4.0 * ((x - 31) / 32.0) ** 2 + 0.8 * math.sin(x * 0.5) + 0.5 * math.sin(x * 1.3 + 1),
    vault=lambda x: 13.5 - 11.5 * smoothstep((x - 2) / 22.0) + 16 * smoothstep((x - 58) / 7.0)
    + 12 * smoothstep((5 - x) / 6.0),
    near_rim=lambda x: 0.6 + 2.2 * vnoise(x, 3, 3.0, 17),
    vines=[(27, 7), (33, 4), (45, 6), (46, 9), (54, 5)],
    ladder=((59.4, 24), (54.0, 46)),
    ferns=[(5, 34, 0), (12, 21, 1), (45, 35, 1), (53, 19, 0)],
    fore=lambda x: 63.8 - 8.5 * smoothstep((x - 40) / 18.0) - 1.5 * vnoise(x, 2, 3.0, 4) if x > 38 else 70,
    fronds=[((64, 60), (50, 49), 3), ((62, 62), (43, 57), 4)],
    swim=((8, 46), (22, 53)),
    leaf=[(46, 13), (43, 17), (45, 22), (41, 26), (42, 31), (37, 35), (39, 40), (35, 45), (36, 49)], leaf_end=(54, 62),
    wheel=(35.2, 26.55, 9.1, 10.35, 0.31, 3),
)
FACE = dict(
    hole=[(57, 1), (55.6, 6), (56, 11), (54.6, 16), (57, 20), (62, 22), (70, 20), (76, 6), (70, 0), (62, 2)],
    top=(62.0, 8.0), sky=4, skim=45, ledges=((35, 1, 2),), land=(26.0, 51.0), half=9.0,
    shore=lambda x: 41.2 + 3.0 * ((x - 31) / 32.0) ** 2 + 0.8 * math.sin(x * 0.5) + 0.5 * math.sin(x * 1.3 + 1),
    vault=lambda x: 28.2 + 4.0 * vnoise(x, 1, 4.5, 23) * smoothstep((37 - x) / 8.0) + 1.2 * vnoise(x, 4, 3, 23) + 5 * smoothstep((9 - x) / 9.0)
    - 1.5 * smoothstep((x - 51) / 3) - 24 * smoothstep((x - 55) / 6.0),
    near_rim=lambda x: 3.0 + 2.6 * vnoise(x, 3, 2.4, 17),
    vines=[(57, 11), (60, 7)],
    ladder=((59.4, 31), (56.0, 48)),
    ferns=[(3, 38, 0), (50, 37, 1)],
    fore=lambda x: 64.2 - 6.5 * smoothstep((x - 44) / 16.0) - 1.5 * vnoise(x, 2, 3.0, 4) if x > 42 else 70,
    fronds=[((65, 62), (52, 52), 3), ((62, 64), (45, 60), 3)],
    swim=((9, 48), (24, 54)),
    leaf=[(59, 12), (57, 17), (58, 22), (55, 26), (50, 30), (46, 34), (42, 39), (38, 44), (37, 49)], leaf_end=(55, 62),
    wheel=(45.5, 24.9, -7.6, 13.5, 0.74, 2),
)
# stalactites: x, the row they leave the rock, length, half-width at the root
SPIKES = {True: [(5, 21, 17, 3.4), (10.5, 14, 10, 2.6), (14.5, 9, 14, 2.4), (19, 5, 8, 2.2), (1, 28, 8, 2.4),
                 (61.5, 18, 8, 2.4)],
          False: [(3, 31, 13, 3.2), (9, 30, 8, 2.4), (15, 29, 13, 2.6)]}


def polygon(pts, per=8):
    """Which pixels lie in a smooth closed curve through pts."""
    out, m = [], len(pts)
    for i in range(m):
        a, b, c, d = (np.array(pts[(i + j) % m], float) for j in (-1, 0, 1, 2))
        for t in np.arange(per) / per:
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    inside = np.zeros((N, N), bool)
    px, py = XX + 0.5, YY + 0.5
    for (x0, y0), (x1, y1) in zip(out, out[1:] + out[:1]):
        if y0 != y1:
            inside ^= ((y0 > py) != (y1 > py)) & (px < (x1 - x0) * (py - y0) / (y1 - y0) + x0)
    return inside


def near(mask):
    """Each pixel's distance to the nearest pixel of mask."""
    ys, xs = np.nonzero(mask)
    return np.sqrt(((YY[..., None] - ys) ** 2 + (XX[..., None] - xs) ** 2).min(axis=2))


def facets(size, seed, light, wide=1.5):
    """Limestone blocks: uneven cells about `size` px across. For each pixel a step up or down: the cell's own tone, its
    lit side towards `light`, and a thin dark joint on the far side."""
    rnd = random.Random(seed)
    pts = []
    for _ in range(5000):
        c = (rnd.uniform(-9, 73), rnd.uniform(-9, 73))
        if all(math.hypot((c[0] - a) / wide, c[1] - b) > size * w for a, b, w in pts):
            pts.append((*c, rnd.uniform(0.75, 1.15)))
    px, py, pw = (np.array(c) for c in zip(*pts))
    warp = np.array([[vnoise(x, y, 5, seed) - 0.5 for x in range(N)] for y in range(N)]) * 3
    dx, dy = (XX[..., None] + warp[..., None] - px) / wide, YY[..., None] + warp[..., None] - py
    d = np.hypot(dx, dy) / pw
    first = np.argsort(d, axis=2)[..., :2]
    d0, d1 = (np.take_along_axis(d, first[..., i:i + 1], 2)[..., 0] for i in (0, 1))
    cx, cy = px[first[..., 0]], py[first[..., 0]]
    to = np.array([light[0] - cx, light[1] - cy])
    to /= np.hypot(*to) + 1e-6
    side = ((XX - cx) * to[0] + (YY - cy) * to[1]) / size
    tone = np.array([noise(i, 7, seed) for i in range(len(pts))])[first[..., 0]] - 0.5
    joint = (d1 - d0 < 0.8) & (side < 0.15)
    return 1.6 * tone + 1.5 * np.clip(side, -0.8, 0.8) - 1.1 * joint


def shaft(L):
    """The shaft's light at each pixel above the water, 0..1, with long soft rays along it."""
    u = (YY - L['top'][1]) / (L['land'][1] - L['top'][1])
    cx = L['top'][0] + (L['land'][0] - L['top'][0]) * u
    d = (XX - cx) / L['half']
    rays = np.array([[vnoise(40 + 4 * q, 3, 1.0, 12) for q in row] for row in np.clip(d, -2, 2)])
    edge = np.clip((1.04 - np.abs(d)) / 0.14, 0, 1)
    return edge * (0.72 + 0.5 * (rays - 0.4)), d


def root_lines(v, L):
    """The roots: each a list of (x, y, shade) from the rim to the water, slightly curved, in uneven groups."""
    if v.art:                        # x at the rim, its row, the row it ends on, how far it drifts, how far it bows, its seed
        specs = [(21.6, 9, 99, -3.0, -1.0, 1), (24.0, 13, 24, -0.6, 0.9, 3), (26.2, 13, 99, -2.6, 1.0, 2),
                 (47.6, 15, 99, -1.6, 1.7, 5), (52.0, 15, 99, 0.6, -1.5, 8), (54.6, 14, 25, -0.4, 0.9, 7)]
    else:
        specs = [(20.6, 29, 99, -1.4, 0.8, 1), (24.6, 29, 36, 0.4, -0.6, 10), (28.4, 29, 99, -1.8, 0.9, 2),
                 (54.4, 25, 99, -1.2, 0.6, 6), (57.6, 22, 32, 0.4, 0.5, 7)]
    out = []
    for x, y0, y1, drift, bend, seed in specs:
        foot = min(y1, int(L['shore'](x)) + 2 + int(3 * noise(seed, 3, 5)))
        path = []
        for y in range(y0, foot + 1):
            u = (y - y0) / max(1, foot - y0)
            px = x + drift * u * u + bend * math.sin(math.pi * u * (1.1 + 0.6 * noise(seed, 1, 5)))
            path.append((int(round(px)), y, 0.75 + 0.5 * noise(y // 3, seed, 9) - 0.2 * u))
        out.append(path)
    return out


# ---- small sprites

# two swimmers on their backs, seen from above: h hair, f face, a arms, b bathing suit, l legs
SWIM_A = [["..aa.......", ".a.hh......", ".a.hff.....", "..a.abb..a.", "....abba.a.", "......bba..", ".......ll..", ".......l.l.", "........l.l"],
          ["..aa.......", ".a.hh......", ".a.hff.....", "..a.abb..a.", "....abba.a.", "......bba..", ".......ll..", "......l..l.", ".......l..."]]
SWIM_B = [[".......hh..", ".a.....ffh.", "..a..ccaa..", "...accc..a.", "...ccc..a..", "..ll.......", ".l.l.......", "l..l......."]]
SKIN_A = {'h': '#2A1628', 'f': '#E09468', 'a': '#C87850', 'b': '#FF5A4C', 'l': '#C87850'}
SKIN_B = {'h': '#6A2C22', 'f': '#FFD0A0', 'a': '#F0B084', 'c': '#FFC62E', 'l': '#F0B084'}

# a swallow in four wheeling poses, flying right (mirrored for left): long thin wings, a small body, a forked tail
BIRD = {'glide': ["#......", ".#.....", "..##...", "#..###.", ".##...."],
        'turn': ["##.....", "..##.##", "...#...", "..#.#.."],
        'climb': ["##....#", "..##.#.", "....#..", "...#...", ".##....", "..#...."],
        'dive': ["....#..", "...#...", ".#.#...", "#.##...", "...##..", ".....#."]}
BIRD_INK = {'#': '#1A1C44'}
FERN = [["..LL..LL..", ".L..LL..L.", "L.lL.lL..L", ".l..gg.l..", "....gl...."],
        [".LL..L.", "L..LL.L", ".lLg..L", "..lgl.."]]
LEAF = [["LL.", ".Ll"], [".L", "Ll", "l."], [".LL", "Ll."], ["L.", "Ll", ".l"]]
LEAF_INK = {'L': '#C6EE4C', 'l': '#2F8A36'}


def stamp(img, grid, x, y, legend, flip=False):
    for j, row in enumerate(grid):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in legend and 0 <= x + i < N and 0 <= y + j < N:
                img[y + j, x + i] = arr(legend[ch])


# ---- the things that move by whole pixels, all on even frames

def ring(k, start, x, y, most, life=10):
    """A ring on the water from frame `start`, when something touches it at (x, y), widening to `most` px: each pixel's
    strength, 0..1."""
    t = k - k % 2 - start
    if not 0 <= t < life:
        return np.zeros((N, N))
    r = 2 + (most - 2) * t / (life - 2)
    d = np.hypot(XX - x, (YY - y) / 0.42)
    return (1 - 0.6 * t / life) * (np.abs(d - r) < 0.75 + 0.5 * np.abs(YY - y) / r)


def birds_at(L, k):
    """Each swallow's (x, y, pose, flying left) at frame k. They wheel twice a loop round one ellipse that leans with the
    shaft, evenly spaced so that each has the air to itself; the first one deepens one lower half of it to skim the water."""
    k -= k % 2
    cx, cy, rx, ry, lean, count = L['wheel']

    def at(k, b):
        a = 2 * math.pi * (2 * (k - SKIM) / FRAMES + 0.25 + b / count)
        y = ry * math.sin(a)
        if b == 0 and abs((k - SKIM + FRAMES // 2) % FRAMES - FRAMES // 2) < FRAMES // 8:
            y += (L['skim'] - cy - ry) * math.sin(a) ** 2
        return cx + rx * math.cos(a) - lean * y, cy + y

    out = []
    for b in range(count):
        (x0, y0), (x, y), (x1, y1) = (at(k + d, b) for d in (-1, 0, 1))
        dx, dy = x1 - x0, y1 - y0
        pose = ('dive' if dy > 0 else 'climb') if abs(dy) > 0.7 * abs(dx) else 'turn' if y < cy else 'glide'
        out.append((x, y, pose, dx < 0))
    return out


def dust(L, beam, open_, seed, count):
    """Motes falling slowly through the shaft, each in columns of its own: [(x, y, start, speed, life, strength)]."""
    rnd, out, used = random.Random(seed), [], set()
    for _ in range(900):
        x, y = rnd.randrange(N), rnd.randrange(6, 40)
        if len(out) < count and all((x, y + j) not in used for j in range(-1, 9)) and \
                all(beam[min(N - 1, y + j), x] > 0.5 and open_[min(N - 1, y + j), x] for j in range(8)):
            used |= {(x + i, y + j) for j in range(-1, 9) for i in (-1, 0, 1)}
            out.append((x, y, rnd.randrange(FRAMES), rnd.uniform(0.14, 0.24), rnd.randint(22, 30), rnd.uniform(0.5, 0.95)))
    return out


# ---- the picture

def scene(v):
    """The 48 frames, each an array of the panel's colours."""
    art, L = v.art, (ART if v.art else FACE)
    rock, wet, pool, leaf = (lut('wp_cenote_' + r) for r in ('rock', 'wet', 'pool', 'leaf'))
    col = {name: np.array([L[name](x) for x in range(N)]) for name in ('shore', 'vault', 'fore', 'near_rim')}
    shore, vault = col['shore'], col['vault']
    hole = polygon(L['hole'])
    beam, across = shaft(L)
    water = YY >= shore[None, :]
    lx, ly = L['land']
    light = (lx + 6, 20)

    # the cavern's far wall: resting step and the steps the sun adds, hue (0 warm .. 1 blue-green)
    to_hole = near(hole)
    to_beam = np.maximum(0, np.abs(across) * L['half'] - L['half'])
    up = shore[None, :] - YY                                   # rows above the water
    still = 3.9 + 0.4 * np.exp(-to_beam / 14)
    gain = 1.8 * np.exp(-to_beam / 7) + 3.6 * np.exp(-to_hole / 2.4)
    tex = facets(4.8 if art else 4.2, 21, light, 1.8)
    roots = root_lines(v, L)
    strands = {(x + i, y) for path in roots for x, y, _ in path for i in (-1, 0, 1)}
    ledge = np.zeros((N, N))
    for base, rise, s in L['ledges']:                          # long ledges round the wall: a lit top over a dark underside
        for x in range(N):
            y = int(round(base - rise * ((x - 31) / 32.0) ** 2 + 3.4 * (vnoise(x, s, 8, 31) - 0.5)))
            if 0 <= y < N - 3 and vnoise(x, s, 5, 77) > 0.22 and (x, y) not in strands:      # no lit bar across a root
                ledge[y, x] += 1.8
                ledge[y + 1, x] -= 1.3
                ledge[y + 2, x] -= 0.8
    foot = np.exp(-np.maximum(0, up - 1) / 1.6)                # light thrown up by the pool on the rock just above it
    far_still = still + 0.85 * tex + 0.6 * ledge + 0.9 * foot
    far_gain = gain + 0.6 * tex * np.exp(-to_beam / 16) + 0.7 * ledge + 1.6 * foot * np.exp(-to_beam / 16)
    far_still = np.where((up > 0) & (up < 1.01), 2.0, far_still)
    far_gain = np.where((up > 0) & (up < 1.01), 0.5, far_gain)
    hue = np.clip((8.5 - up) / 7.0, 0, 1) * np.clip(0.35 + to_beam / 12, 0, 1)
    hue = np.round(hue * 4) / 4

    # the near vault
    v_mask = (YY < vault[None, :]) & ~hole
    tex2 = facets(6.0, 5, light, 1.5)
    lip = np.exp(-np.maximum(0, vault[None, :] - YY) / 2.5)
    v_still, v_gain = 1.4 + 0.7 * tex2 + 0.4 * lip, 1.6 * lip + 3.2 * np.exp(-to_hole / 2.6) + 0.35 * tex2 * lip

    spikes = []
    for x, y0, n_, w in SPIKES[art]:
        for y in range(y0 - 2, y0 + n_):
            half = w * (1 - max(0, y - y0) / n_) ** 1.1
            for px in range(int(x - 4), int(x + 6)):
                o = px + 0.5 - x
                if abs(o) <= max(0.45, half) and 0 <= px < N and 0 <= y < N:
                    s = o / max(0.6, half) * (1 if x < lx + 12 else -1)
                    grow = min(1, max(0, y - y0 + 1) / 4)             # out of the dark rock it hangs from
                    spikes.append((px, y, 1.7 + (0.3 + 1.6 * s) * grow, (1.0 + 3.4 * max(-0.3, s)) * grow))

    # the opening: sunlit rock on its far side, jungle above it, then the sky; leaves droop from its near edge
    below = np.full(N, -99.0)
    for x in range(N):
        ys = np.nonzero(hole[:, x])[0]
        if len(ys):
            below[x] = ys.max()
    rim = below[None, :] - YY                                  # rows up from the far lip
    tuft = np.array([[2.0 + 2.4 * vnoise(x, 1, 3.2, 8) for x in range(N)] for _ in range(N)])
    top_leaf = np.array([[4.6 + 5.0 * vnoise(x, 5, 3.0, 14) + 2.4 * math.exp(-((x - 43) / 4.0) ** 2) * art for x in range(N)] for _ in range(N)])
    leaf_tex = np.array([[3.4 + 6.2 * vnoise(x * 1.2, y * 1.6, 2.2, 3) for x in range(N)] for y in range(N)])
    droop = hole & (YY < col['near_rim'][None, :])
    vines = [(x + int(round(0.7 * math.sin(y * 0.8 + x))), y, 3.0 + 3.0 * (y % 3 == 0)) for x, y1 in L['vines']
             for y in range(0 if art else 3, y1)]

    # the pool
    ell = np.hypot((XX - lx) / (L['half'] * 1.45), (YY - ly) / 6.0)
    down = np.hypot((XX - (lx - (YY - ly) * 0.4)) / (L['half'] * 1.2), np.maximum(0, YY - ly) / 17.0)   # the glow going on down
    patch = np.clip((1.06 - ell) / 0.16, 0, 1)                 # where the shaft meets the surface
    glow = np.maximum(0.8 * np.clip(1.5 - ell, 0, 1), 0.8 * np.clip(1.35 - down, 0, 1) * (YY > ly - 3))
    haze = np.exp(-np.maximum(0, ell - 0.9) / 1.0)
    bottom = facets(3.4, 44, (lx, 30), 1.9)
    shelf = np.clip((YY - shore[None, :] - 1) / 5, 0, 1)
    w_still = 3.4 + 2.4 * haze + 1.4 * glow + 0.5 * patch - 1.2 * (1 - shelf)
    w_gain = 2.2 * haze + 4.8 * glow + 1.2 * patch

    # slow nets of light: two families of wavy lines that cross, each lighting a pixel once a loop
    n1, n2 = (np.array([[vnoise(x, y, 6, q) for x in range(N)] for y in range(N)]) for q in (61, 62))
    ph1, ph2 = XX / 13 + YY / 17 + 1.5 * n1, -XX / 15 + YY / 12 + 1.5 * n2
    net_rock = np.clip(1 - np.maximum(0, np.abs(up - 4) - 2) / 5, 0, 1) * np.exp(-to_beam / 22)

    fore = YY >= col['fore'][None, :]
    fore_up = np.exp(-(YY - col['fore'][None, :]) / 1.4)
    fore_tex = facets(4.0, 9, (lx, 30), 1.6)
    motes = dust(L, beam, ~water & ~hole & ~v_mask & ((YY > 28) | (XX > 55) | art), 3, 15 if art else 10)
    (ax, ay), (bx, by) = L['ladder']
    touch = birds_at(L, SKIM)[0][0]
    out = []

    def tones(s, lit):
        return {ch: wk.shade('wp_cenote_leaf', round(2 * (t + lit * s)) / 2) for ch, t in (('L', 6.2), ('l', 4.2), ('g', 2.4))}

    def frond(img, root, tip, rise, s):
        """One fern frond at our feet: a stem that arches from root to tip, with leaflets on both sides that shorten to the tip."""
        ink = {c: arr(h) for c, h in tones(s, 1.8).items()}
        (x0, y0), (x1, y1) = root, tip
        path = []
        for t in range(61):
            t /= 60
            q = (int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t - rise * 4 * t * (1 - t))))
            if q not in path:
                path.append(q)
        for i, (x, y) in enumerate(path):
            size = round(3.4 * (1 - i / len(path)) + 0.4)
            for j in range(1, size + 1):
                if i % 2 and i > 2:
                    for dx, dy, c in ((j // 2, -j, 'L'), (-(j // 2), j, 'l')):
                        if 0 <= x + dx < N and 0 <= y + dy < N:
                            img[y + dy, x + dx] = ink[c]
        for x, y in path:
            if 0 <= x < N and 0 <= y < N:
                img[y, x] = ink['g']

    for k in range(FRAMES):
        s = round(sun(k) * 24) / 24.0
        net = np.zeros((N, N))
        for ph in (ph1, ph2):
            u = (k / FRAMES - ph) % 1.0
            net = np.maximum(net, np.clip(1 - np.abs(u - 0.5) / 0.13, 0, 1))
        step = far_still + far_gain * s + 2.6 * net * net_rock * s
        img = look(rock, step) * (1 - hue[..., None]) + look(wet, step) * hue[..., None]
        for x, y, kind in L['ferns']:
            stamp(img, FERN[kind], x, y, tones(s, 1.2))
        img = np.where(v_mask[..., None], look(rock, v_still + v_gain * s), img)
        for x, y, a, b in spikes:
            img[y, x] = look(rock, np.array(a + b * s))
        # the opening
        m = min(1, s)
        low = arr('#C8E6EC') * (1 - m) + arr('#FFFBE0') * m
        high = arr('#8FB6C8') * (1 - m) + arr('#8CDCF4') * m
        t = np.clip((YY - L['sky']) / 8, 0, 1)[..., None]
        img = np.where(hole[..., None], high * (1 - t) + low * t, img)
        img = np.where((hole & (rim < top_leaf))[..., None], look(leaf, leaf_tex + 1.4 * s - 1), img)
        img = np.where((hole & (rim < tuft))[..., None], look(rock, 6.0 + 4.6 * s + tex), img)
        img = np.where(droop[..., None], look(leaf, leaf_tex * 0.6 + 0.8 * s), img)
        for x, y, a in vines:
            if 0 <= x < N and hole[y, x]:
                img[y, x] = look(leaf, np.array(a + s))
        # the ladder, leaning on the wall
        for y in range(ay, by + 1):
            x = int(round(ax + (bx - ax) * (y - ay) / (by - ay)))
            for i in range(5):
                if x + i < N and (i in (0, 4) or (y - ay) % 3 == 1 and y < by - 2):
                    img[y, x + i] = arr(mix(*WOOD, min(1, (0.34 if i == 4 else 0.62 if i else 0.8) * (0.35 + 0.65 * s))))
        # the pool, its rings, and the ladder's foot in it
        wst = w_still + w_gain * s + bottom * (0.35 + 1.1 * glow) + 1.7 * net * s * (0.25 + glow)
        wst = wst + 3.4 * beam * np.clip(1 - (YY - ly + 6) / 8, 0, 1) * s
        rings = np.maximum(ring(k, LAND, L['leaf'][-1][0] + 1, L['leaf'][-1][1] + 1, 11, 12),
                           ring(k, SKIM, touch, L['skim'] + 2, 7, 8))
        wst = wst + np.where(w_still + w_gain > 12, -5.0, 4.5) * rings       # dark over the bright patch, light beyond it
        img = np.where(water[..., None], look(pool, wst), img)
        # the shaft, in front of the far wall and behind the near vault
        a = np.where(water, beam * np.clip(1 - (YY - ly + 6) / 8, 0, 1), beam)
        a = np.where(v_mask, 0, a) * np.where(hole, 0.3, 1)
        a = np.round(a * 8) / 8 * 0.66 * s
        u = np.clip((YY - 8) / 34, 0, 1)[..., None]
        ray = arr(SUN_PALE) * (1 - u) + arr(SUN_GOLD) * u
        a = np.where(water, 0.3 * a, a)
        ray = ray * min(1, s) + arr(SUN_DIM) * (1 - min(1, s))
        img = img * (1 - a[..., None]) + ray * a[..., None]
        # the roots, fine strands against the light
        for path in roots:
            for x, y, sh in path:
                if 0 <= x < N and not v_mask[y, x]:
                    img[y, x] = arr(mix(*ROOT, round(8 * min(1, sh * (0.35 + 0.4 * min(1, s)))) / 8))
        for x, y, start, speed, life, most in motes:
            i = (k - start) % FRAMES
            if i < life:
                env = smoothstep(min(1, i / 7, (life - i) / 7)) * most * min(1, s)
                fy = y + speed * i
                for q, w in ((int(fy), 1 - fy % 1), (int(fy) + 1, fy % 1)):
                    img[q, x] = img[q, x] * (1 - w * env) + arr('#FFFFF4') * w * env
        # the swimmers, each over a soft shadow on the bottom
        for (x, y), poses, ink, beat, off in ((L['swim'][0], SWIM_A, SKIN_A, 6, 0), (L['swim'][1], SWIM_B, SKIN_B, 48, 0)):
            grid = poses[((k + off) // beat) % len(poses)]
            for j, row in enumerate(poses[0]):
                for i, ch in enumerate(row):
                    if ch != '.' and y + j + 3 < N:
                        q = (y + j + 3, x + i - 1)
                        img[q] = look(pool, np.array(wst[q] - 2.4))
            stamp(img, grid, x, y, ink)
        # the leaf
        e = k - k % 2
        path = L['leaf']
        i = (e - LAND) // 2 + len(path) - 1
        if 0 <= i < len(path):
            stamp(img, LEAF[i % 4], *path[i], LEAF_INK)
        elif i >= len(path):
            t = min(1, (i - len(path) + 1) / 13)
            x, y = (p + (q - p) * t for p, q in zip(path[-1], L['leaf_end']))
            stamp(img, LEAF[(len(path) - 1) % 4], int(round(x)), int(round(y)), LEAF_INK)
        for x, y, pose, left in birds_at(L, k):
            over = np.zeros((N, N, 3))
            stamp(over, BIRD[pose], int(round(x)) - 3, int(round(y)) - 2, BIRD_INK, left)
            seen = over.any(axis=2) & ~v_mask & (art | (YY > 27))   # it passes out of sight behind the roof
            if seen.sum() > 5:
                img = np.where(seen[..., None], over, img)
        # the near rock at our feet, with its ferns
        img = np.where(fore[..., None], look(rock, 1.6 + 0.7 * fore_tex + fore_up * (1.2 + 2.6 * s)), img)
        for root, tip, rise in L['fronds']:
            frond(img, root, tip, rise, s)
        out.append(img)
    return out


def settle(frames, delta=4):
    """Let any pixel that would turn lighter, darker and lighter again within half a second (a bird crossing as the sun
    dims) change on even frames only: each of its colours then lasts two frames, which the comfort rule allows."""
    lum = np.stack(frames) @ [0.299, 0.587, 0.114]
    d = np.roll(lum, -1, axis=0) - lum
    turns = np.where(np.abs(d) >= delta, np.sign(d), 0)
    held = 0
    for y in range(N):
        for x in range(N):
            runs = []
            for k in np.nonzero(turns[:, y, x])[0]:
                if not runs or runs[-1][2] != turns[k, y, x]:
                    runs.append((int(k), int(k), turns[k, y, x]))
                else:
                    runs[-1] = (runs[-1][0], int(k), runs[-1][2])
            runs += [(a + FRAMES, b + FRAMES, way) for a, b, way in runs[:2]]
            if any(third[0] - first[1] < 4 for first, third in zip(runs, runs[2:])):
                held += 1
                for k in range(1, FRAMES, 2):
                    frames[k][y, x] = frames[k - 1][y, x]
    print(f'settled {held} pixels')


def paint(v):
    frames = scene(v)
    settle(frames)
    if not v.art:                                               # the roof behind the clock: even, and still
        for f in frames:
            for y in range(28):
                for x in range(10, 55):
                    f[y, x] = frames[0][y, x]
    cells = [{(x, y): wk.hexc(f[y, x]) for y in range(N) for x in range(N)} for f in frames]
    for (x, y), c in cells[0].items():
        v.back.put(x, y, wk.C(c))
    if not v.art:
        cells = [{q: c for q, c in f.items() if v.free(*q)} for f in cells]
    wk.press(v, cells, 'light')


if __name__ == '__main__':
    _, problems, code = wk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 background={"gradient": [ROOF, ROOF]}, skies={"the cavern's roof": [(0, ROOF), (63, ROOF)]})
    wk.review(SLUG, face_keys=(0, 12, 24, 36), art_keys=(0, 12, 24, 36))
    wk.finish(problems, code)
