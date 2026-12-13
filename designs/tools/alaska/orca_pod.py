"""orca-pod: Orca Pod, a spare of Alaska. A narrow strait at dawn: steep, dark spruce islands stand one behind another
on both sides, each paler than the one before it, until the last is hardly more than the pearl-grey mist. The water is
smooth, pewter and blue-green, and holds the islands upside down; between them one long pale lane of light comes down
the middle. All is cool and silver and quiet.

The story, once a loop: the strait is still. A first soft plume of breath, and a pod of orcas rises in step, one after
another down a loose line, like a slow wave: fin tip, head and white patch, the long back and a wisp of breath, then
the roll, head first. The calf comes up half a beat late, behind its mother, and hurries. The wave runs down the line
once more, further along, with the calf in its place now. The last fin, the big bull's, slides under; rings spread and
fade and the mist closes.

Each orca is a drawing in five poses, cut off at its own line of water, and keeps its own lane. It moves on a pixel
with each pose, and holds still while its back is highest, its white patch on the same pixels from head to back: so no
pixel lies under a dark back more than twice a loop. The face has the same strait, its islands in the side columns and
its water lower."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alaska_kit as ak  # noqa: E402
from alaska_kit import N, ease, mix, noise, tone, vnoise  # noqa: E402

SLUG = 'orca-pod'
META = {"title": "Orca Pod", "category": "nature", "start": 20,
        "description": "A pod of orcas rises and dives in step through a misty strait between dark spruce islands. "
                       "#alaska #orca #pixelart"}

ak.register_ramps({'ak_orca_sea': ak.make_ramp(['#25505C', '#427480', '#6C98A2', '#A2BEC4', '#DDE8E8']),
                   'ak_orca_wood': ak.make_ramp(['#0E2630', '#17383F', '#285250', '#487264', '#83A088'])})
SKY = [(0, '#BFCDD6'), (12, '#CCD7DC'), (26, '#DEE4E2'), (34, '#EAECE6'), (63, '#EAECE6')]
MIST, MIST_SHADE = '#EDF0EC', '#CBD7DC'         # in the lane of light, and away from it
LANE = 34                                       # the column the light comes down


# ---- the orcas, facing right. k black, b gloss along the back, w the white patch by the eye, s the grey saddle;
# m half under water; f a fleck of light where the water parts

ORCA = {'k': '#101A2C', 'b': '#3C5474', 'w': '#F4F8F6', 's': '#6C8092'}
WET = {'m': ('#101A2C', .5), 'f': ('#EEF4F2', .6)}
BULL = {
    'tip':  [".....k...........",
             ".....kk..........",
             "......kk.........",
             "....f..mm........"],
    'head': [".....k...........",
             ".....kk..........",
             "......kk.bbbb....",
             "......kkkkkkkbb..",
             ".....bkkkkkkkkkb.",
             ".....kkkkkkkwwkkb",
             ".....mkkkkkkkwwkm",
             "....f..mmm.mmmm.."],
    'back': [".....k...........",
             ".....kk..........",
             "......kk.........",
             "......kk.........",
             "......kkk........",
             ".....bkkkbbb.....",
             "...bbsskkkkkbb...",
             "..bkksskkkkkkkbb.",
             ".kkkkkkkkkkwwkkkb",
             ".mkkkkkkkkkkwwkkm",
             "f.mm.mmmmmmmm..f."],
    'roll': ["......k..........",
             "......kk.........",
             ".......kk........",
             "....bbbkkkbb.....",
             "..bbsskkkkkkb....",
             ".kksskkkkkkkkb...",
             ".kkkkkkkkkkkkk...",
             "mkkkkkkkkkkkkm...",
             "..mmmmmmmmmm.f..."],
    'fin':  ["......k..........",
             "......kk.........",
             "...bbbbkkb.......",
             "..kksskkkkb......",
             ".mkkkkkkkkm......",
             ".f..mmm.mm......."]}
COW = {
    'tip':  ["...kk........",
             "....kk.......",
             ".....mm......"],
    'head': ["...kk........",
             "....kk.bbb...",
             "....bkkkkkbb.",
             "...bkkkkkwwkb",
             "...mkkkkkkwwm",
             ".....mm.mmm.."],
    'back': ["...kk........",
             "....kk.......",
             "...bbkkbbb...",
             "..bsskkkkkbb.",
             ".kksskkkwwkkb",
             ".mkkkkkkkwwkm",
             "f.m.mmmmmm.."],
    'roll': ["....kk.......",
             ".....kk......",
             "..bbbkkbb....",
             ".bsskkkkkb...",
             ".kksskkkkkb..",
             "mkkkkkkkkkm..",
             "..mmmmmmmm.f."],
    'fin':  ["....kk.......",
             "..bbbkkb.....",
             ".bksskkkb....",
             ".mkkkkkkm....",
             "...mm.mm....."]}
CALF = {
    'tip':  ["...k....",
             "...mm..."],
    'head': ["...kb...",
             "..bkkkb.",
             "..kkkkwk",
             "..mkkkww",
             "...mm.m."],
    'back': ["...k....",
             "..bkkb..",
             ".bkkkwkb",
             ".mkkkwwm",
             "..mm.mm."],
    'roll': ["...k....",
             "..bkbb..",
             ".bkkkkb.",
             ".mkkkkm.",
             "..mm.m.."],
    'fin':  ["...k....",
             "..bkkb..",
             "..mkkm.."]}
SMALL = {p: ak.shrunk(rows, (), (2, 7)) for p, rows in COW.items()}
POSES = [(0, 'tip'), (2, 'head'), (4, 'back'), (8, 'roll'), (10, 'fin'), (12, 'tip'), (14, None)]
ON = [(0, 1), (4, 2), (8, 3), (10, 4), (12, 5)]      # how far on it has swum: still while its back is highest

# (sprites, its middle column as it first shows, its row on the art and the face, the two frames it first shows,
# how big its breath is, how far on it is the second time)
POD = [(SMALL, 41, 36, 41, (5, 22), 0.75, 10),
       (COW, 29, 41, 46, (8, 25), 0.9, 12),
       (COW, 18, 46, 51, (11, 28), 1.0, 14),
       (CALF, 21, 51, 56, (14, 29), 0.6, 18),
       (BULL, 9, 59, 61, (15, 32), 1.15, 14)]


def rises(art):
    """Every rise of every orca: (sprites, column, row, first frame, breath)."""
    for rows, x, ya, yf, starts, size, on in POD:
        for i, t in enumerate(starts):
            yield rows, x + i * on, ya if art else yf, t, size


def orcas(f, worth, k, art):
    for rows, x, y, t, _ in rises(art):
        a = k - t
        pose = ak.at_frame(POSES, a) if 0 <= a < 14 else None
        if not pose:
            continue
        grid, wide = rows[pose], len(rows[pose][0])
        x0 = x - wide // 2 + ak.at_frame(ON, a)
        for j in range(1, 5):                                   # a soft reflection, broken by the water
            for i in range(wide):
                q = (x0 + i, y + j)
                body = any(row[i] in 'kbsw' for row in grid[max(0, len(grid) - 1 - 2 * j):])
                if (body and q in f and 2 + j // 2 <= i < wide - 2 - j // 2
                        and noise(q[0] // 2, q[1], 31) > .18 + .14 * j):
                    f[q] = mix(f[q], '#2A4454', .34 - .06 * j)
        ak.place(f, worth, grid, ORCA, x0, y - len(grid) + 1, eyes='w', head='s')
        for j, row in enumerate(grid):
            for i, ch in enumerate(row):
                q = (x0 + i, y - len(grid) + 1 + j)
                if ch in WET and q in f:
                    f[q] = mix(f[q], *WET[ch])


# ---- breath: a wisp of two or three slanting strands, three frames growing and five fading as it drifts back

BREATH = [(.5, .3, 0), (.8, .42, 0), (1, .48, 0), (1, .42, 0), (1, .34, 1), (1, .25, 1), (.95, .16, 2), (.9, .08, 2)]
STRANDS = [(-1.9, 3.7, 0), (-.5, 5.2, 0), (1.3, 4.3, 1)]        # how far back or on its tip leans, its height, its root


def plumes(f, k, art):
    for rows, x, y, t, size in rises(art):
        a = k - t - 3
        if not 0 <= a < len(BREATH):
            continue
        tall, strong, back = BREATH[a]
        grid = rows['back']
        wide = len(grid[0])
        at = wide - (4 if wide > 9 else 2)                      # over the front of the head, well before the fin
        x0 = x - wide // 2 + 2 + at
        y0 = y - len(grid) + min(j for j, row in enumerate(grid) if row[at] != '.')
        for n, (lean, high, root) in enumerate(STRANDS[:3 if size > .8 else 2]):
            high = round(high * min(1.1, .35 + .7 * size) * tall)
            for j in range(root, high):
                u = j / max(1, high - 1)
                if a > 3 and noise(n, j, t) < .16 * (a - 3):    # it thins out as it fades
                    continue
                q = (round(x0 + lean * u - back * (.4 + .6 * u)), y0 - j)
                if q in f and (art or q[1] > 28):
                    f[q] = mix(f[q], '#E6EDEE', strong * (1 - .35 * u))


# ---- rings where each one went under

def rings(f, k, art):
    for rows, x, y, t, size in rises(art):
        a = (k - t - 14) % ak.FRAMES
        if a >= 10:
            continue
        a = a // 2
        r, strong = 4 + 2.1 * a, .5 * (1 - a / 5)
        cx = x + 5
        for yy in range(y - 6, min(N, y + 7)):
            for xx in range(max(0, int(cx - 18)), min(N, int(cx + 19))):
                d = math.hypot(xx - cx, (yy - y) * 3.0) / (.55 + .45 * size)
                on = max(0, 1 - abs(d - r) / 1.7) * strong
                if on > .03 and (art or yy > 34):
                    f[(xx, yy)] = mix(f[(xx, yy)], '#EEF6F4', on)


# ---- the islands

def spit(crest, sea, end, way):
    """A crest that runs out past its steep end (column `end`) in a low point of rock."""
    def at(x):
        out = (x - end) * way
        return crest(x) if out <= 0 and crest(x) < sea - 2 else sea - (2 if out < 1 else 1 if out < 3 else 0)
    return at


def land(art):
    """Each island from far to near: (from column, to column, its crest, its line of water, haze, trees low and high)."""
    def fall(x, at, top, foot, reach, power=1.5, seed=0):        # steep at its end, rounded on top
        u = min(1, abs(x - at) / reach)
        return top + (foot - top) * (u ** power * .86 + .14 * ease(u * 3 - 2)) + 1.5 * (vnoise(x, seed, 4, seed) - .5)

    if art:
        return [(17, 55, lambda x: 14 + 12 * (abs(x - 41) / 24) ** 1.3 + 2 * vnoise(x, 1, 5, 4), lambda x: 27, .84,
                 (2, 4)),
                (0, 31, lambda x: fall(x, 12, 12, 28, 19, 1.7, 5), lambda x: 28, .66, (3, 6)),
                (41, 63, lambda x: fall(x, 60, 8, 29, 19, 1.5, 7), lambda x: 29, .5, (3, 7)),
                (-2, 22, spit(lambda x: fall(x, 0, 6, 32, 19, 1.6, 9), 32, 18, 1), lambda x: 32, .13, (6, 10)),
                (48, 65, spit(lambda x: fall(x, 67, 10, 34, 16, 1.2, 11), 34, 52, -1), lambda x: 34, .04, (6, 11))]
    return [(12, 58, lambda x: 30 + 3 * (abs(x - 41) / 24) ** 1.3 + 1.4 * vnoise(x, 1, 5, 4), lambda x: 33, .84, (2, 3)),
            (0, 27, lambda x: fall(x, -2, 20, 34, 27, .62, 5), lambda x: 34, .66, (2, 4)),
            (40, 63, lambda x: fall(x, 66, 15, 34, 25, .5, 7), lambda x: 34, .5, (2, 5)),
            (-2, 15, spit(lambda x: fall(x, -2, 14, 37, 14, .8, 9), 37, 11, 1), lambda x: 37, .13, (5, 8)),
            (50, 65, spit(lambda x: fall(x, 67, 17, 39, 14, .8, 11), 39, 54, -1), lambda x: 39, .04, (5, 9))]


def air(x):
    return mix(MIST, MIST_SHADE, ease(abs(x - LANE) / 34))


def spruce(x, foot, h, tones, seed):
    """A narrow spruce that only widens from its bare tip down, its side towards the light (the lane) paler."""
    out, tip, sun = {}, 1 if h < 5 else 2, 1 if x < LANE else -1
    for j in range(h):
        wide = 0 if j < tip else 1 + int(h > 6 and j > .55 * h and (j + seed) % 3 > 0) + int(h > 9 and j > .8 * h)
        left, right = (wide, wide - (j == tip)) if seed % 2 else (wide - (j == tip), wide)
        for d in range(-max(0, left), max(0, right) + 1):
            s = .9 if d * sun > 0 else .45 if d == 0 else .08
            s *= 1.15 - .75 * j / h                              # its crown stands out from the foot of the one behind
            out[(x + d, foot - h + 1 + j)] = tone('ak_orca_wood', tones[0] + (tones[1] - tones[0]) * s)
    return out


def island(spec, seed):
    """Ranks of spruces down a steep slope to a pale line of shore, its foot lost in mist."""
    x0, x1, crest, sea, haze, (low, high) = spec
    px, step, ranks = {}, 3 if high < 6 else 4, 8
    for x in range(max(0, x0), min(N - 1, x1) + 1):
        for y in range(round(crest(x)), sea(x) + 1):
            px[(x, y)] = tone('ak_orca_wood', 1.0 + 1.6 * vnoise(x, y, (2.0, 3.0), seed))
    for r in range(ranks):
        x, i = x0 + (r * 2) % 3, 0
        while x <= x1:
            foot = round(crest(x)) + 1 + r * step
            h = min(round(low + (high - low) * noise(x, i, seed + r)), round(sea(x) - crest(x)) + 2)
            if foot <= sea(x) - 1 and crest(x) < sea(x) - 2:
                for q, c in spruce(x, min(foot, sea(x) - 1), h, (.6, 6.6 + .8 * (r == 0)), i + r).items():
                    if q[1] <= sea(x):
                        px[q] = c
            x, i = x + max(2, round((high * .42 + 1) * (.6 + .8 * noise(i, x, seed + r + 1)))), i + 1
    for x, y in [(x, y) for x in range(N) for y in range(N) if (x, y) not in px]:       # no pinhole of sky in the trees
        if all(q in px for q in ((x - 1, y), (x + 1, y), (x, y - 1))):
            px[(x, y)] = tone('ak_orca_wood', 1.2)
    out = {}
    for (x, y), c in px.items():
        if 0 <= x < N and 0 <= y < N:
            lift = ease((y - sea(x) + 8) / 8) * .5 * (.35 + haze)        # mist gathers at its foot
            if haze < .2 and y >= sea(x) - 1:                            # rock at the water's edge
                c = mix('#3C525A', '#70868A', vnoise(x, y, (2.5, 1), seed))
            out[(x, y)] = ak.hazed(c, haze + (1 - haze) * lift, mix(air(x), '#B4C8CE', .55 * (1 - haze)))
            if y == sea(x) and haze < .6 and max(0, x0 + 2) <= x <= x1 - 2:
                out[(x, y)] = mix(out[(x, y)], '#C4D2D0' if noise(x, 5, seed) > .3 else '#8CA2A6', .6)
    return out


_STILL = {}


def still(art):
    sky = ak.ground(SKY)
    top = 27 if art else 33
    for (x, y), c in sky.items():
        if art or y > 25:
            glow = max(0, 1 - math.hypot((x - LANE) / 1.3, y - top + 3) / 19)
            sky[(x, y)] = mix(c, '#FBF8EC', .85 * glow ** 1.2 * (1 if art else ease((y - 25) / 6)))
    specs, layers, edge, points = land(art), [], [top] * N, set()
    for i, s in enumerate(specs):
        px = island(s, 20 + 7 * i)
        layers.append(px)
        for x in range(N):
            if max(0, s[0]) <= x <= s[1] and s[2](x) <= s[3](x):
                if i > 2 and s[2](x) >= s[3](x) - 2:            # a low point of rock has the strait behind it
                    points.update((x, y) for y in range(round(s[2](x)), s[3](x) + 1))
                else:
                    edge[x] = max(edge[x], s[3](x))
    return sky, layers, edge, points


# ---- mist and water

def closing(k):
    """How far the mist has closed: 1 as the loop joins, 0 while the pod is up."""
    k = k % ak.FRAMES
    return max(1 - ease((k + 1) / 9), ease((k - 38) / 9))


def fog(f, k, art, row, high, low, strong, length, way, seed):
    for x in range(N):
        mid = row + 1.4 * math.sin(x / 8.0 + seed)
        for y in range(max(0 if art else 28, math.floor(mid - high)), min(N - 1, math.ceil(mid + low)) + 1):
            body = ease(1 - (mid - y) / high) if y < mid else ease(1 - (y - mid) / low)
            if not art:
                body *= ease((y - 27) / 4)
            turn = way * k / ak.FRAMES - x / length - y / 34 + .5 * vnoise(x, y * 2.2, (15, 9), seed)
            a = strong * body * (.5 + .34 * math.cos(2 * math.pi * turn) + .6 * closing(k))
            if a > .01:
                f[(x, y)] = mix(f[(x, y)], air(x), min(.97, a))


def water(f, k, art, edge, points, src):
    """Smooth water: each column holds its own shore upside down, and the lane of light comes down the middle."""
    top, turn = min(edge), 2 * math.pi * k / ak.FRAMES
    for y in range(top + 1, N):
        deep = (y - top) / (N - top)
        sway = .9 * math.sin(turn + y / 2.6) * min(1, deep * 4)
        for x in range(N):
            j = y - edge[x]
            if j <= 0 or (x, y) in points:
                continue
            base = tone('ak_orca_sea', 6.6 - 2.5 * deep + 1.5 * (vnoise(x + sway, y, (11, 1.6), 3) - .5)
                        + .35 * math.sin(turn + x / 9 + y / 2.2))
            xs = min(N - 1, max(0, round(x + sway)))
            up = max(0, edge[x] - 1 - j)
            far = 1 + j // 6
            near = [src[(min(N - 1, max(0, xs + i)), up)] for i in (-far, 0, far)]
            mirror = mix(mix(near[0], near[2], .5), near[1], .45)
            c = mix(base, mirror, .68 * max(0, 1 - j / (24 if art else 22)) ** .8)
            bend = 2.2 * math.sin(y / 7.0 + .6) * deep + sway
            half = 3.2 + 8.5 * deep ** 1.1
            d = abs(x - LANE - bend) / half
            ragged = 1.25 * (vnoise(x * .5 + sway * .5, y, (5, 1.15), 8) - .5) * (.4 + deep)
            on = ease(1.45 - 1.25 * d + ragged)
            if (x, y - 1) in points or (x, y - 2) in points:            # its own short reflection
                c = mix(c, '#4C666C', .4)
            f[(x, y)] = mix(c, '#E9EEE9', round(8 * on * (.86 - .3 * deep)) / 8)


def frame(k, art):
    if art not in _STILL:
        _STILL[art] = still(art)
    sky, layers, edge, points = _STILL[art]
    h = ak.even(k)
    f, worth, low = dict(sky), {}, 0 if art else 6
    for i, px in enumerate(layers):
        ak.lay(f, px)
        if i == 0:
            fog(f, h, art, 25 + low, 6, 4, .7, 64, 1, 2)
        elif i == 2:
            fog(f, h, art, 26 + low, 6, 4, .75, 60, -1, 5)
    water(f, h, art, edge, points, dict(f))
    fog(f, h, art, 29 + low, 4, 4.5, .45, 66, 1, 8)
    rings(f, k, art)
    plumes(f, k, art)
    orcas(f, worth, k, art)
    return f, worth


KEYS = [0, 10, 14, 18, 20, 30, 37, 46]

if __name__ == '__main__':
    problems, code = ak.build(SLUG, frame, META, text='dark')
    ak.review(SLUG, KEYS)
    ak.finish(problems, code)
