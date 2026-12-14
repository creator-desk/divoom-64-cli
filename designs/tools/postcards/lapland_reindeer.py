"""lapland-reindeer: Lapland, a spare design of Winter Postcards (undated).

The picture. A blue-green winter night. One small log cabin, deep red with pale corner boards, sits under a cushion of snow
as thick as its walls are high, with a gold window and a lantern beside its door. Round it stand narrow spruces so heavy
with snow that their tops bow over; every cushion has dark needles under it, so that they stay trees. Over them hangs one
broad ribbon of green light with a violet hem, and the snow takes its colour. Three reindeer, grey-brown with pale necks,
wait for their supper, and a mountain hare sleeps under the near spruce with its ears laid back.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on one shared beat: of every three frames two may change and the
third holds (`pose`). The door opens and a fan of gold falls over the snow (OPEN). Someone in a thick green coat steps out
and tips moss from a bucket (MOSS). The two big reindeer eat. The youngest takes the hare for a lump of snow and puts its
nose on it. The hare opens an eye, the young one starts back with all four legs spread, and a cushion of snow lets go of the
spruce (SLIDE) and buries the hare up to its ears. The ears turn left, turn right and hop away through the snow. The person
laughs and goes in, the door closes, new snow settles on the spruce, and the hare comes back to sit where it was.

How it is drawn. `lights` has one lower hem (HEM) that sways as a single wave, and a fold 27 px wide that moves along it
once a loop, in sixteen close steps: a pixel brightens once and dims once. `spruce` is built from tiers, each a rounded
cushion over a ragged dark underside, and a bowed top of overlapping blobs. `lamp` gives one light value for each place on
the ground, and `warm` takes the snow from teal through dusty rose to gold, never through olive.

The face has the same ground. Its spruces are slimmer and stand in the side columns, and its light lies in a low band behind
the cabin and climbs beside the clock, where nothing changes from x 10 to 54 above row 28."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise, near_calm  # noqa: E402

SLUG = 'lapland-reindeer'
POSES = 32
META = {"title": "Lapland", "category": "nature",
        "description": "A red cabin glows under the northern lights while three reindeer have their supper, and the youngest "
                       "meets a lump of snow with ears. #lapland #reindeer #pixelart"}
TEXT = ('#F2FFF0', '#FFE08C')

pk.register_ramps({name: pk.make_ramp(keys) for name, keys in {
    'wp_lap_snow': ['#0F2C4C', '#1B5068', '#37828C', '#72C0B0', '#D6F8DC'],
    'wp_lap_fir': ['#04141F', '#07262C', '#0E4040', '#1E6254', '#48967A'],
    'wp_lap_red': ['#32101F', '#641A28', '#A42A2E', '#D6483A', '#F48A58'],
    'wp_lap_gold': ['#5A4660', '#A0686A', '#E09C5C', '#FFCB68', '#FFF0B4'],
    'wp_lap_lights': ['#0A2A3E', '#0E5458', '#1C9270', '#58D68C', '#C8FFB4']}.items()})

SKY = {True: [(0, '#061530'), (14, '#08213C'), (27, '#0C3550'), (38, '#186670'), (63, '#186670')],
       False: [(0, '#061530'), (12, '#07203A'), (27, '#0A3048'), (38, '#186670'), (63, '#186670')]}


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def snow(s):
    return shade('wp_lap_snow', round(s * 2) / 2)


def fir(s):
    return shade('wp_lap_fir', s)


def red(s):
    return shade('wp_lap_red', s)


def curve(points, x):
    for a, b in zip(points, points[1:]):
        if x <= b[0]:
            return a[1] + (b[1] - a[1]) * smoothstep((x - a[0]) / (b[0] - a[0]))
    return points[-1][1]


# ---- the story, by pose

OPEN = {2: .15, 3: .35, 4: .55, 5: .8, 25: .8, 26: .55, 27: .3, 28: .1}
MOSS = (9, 10, 12, 26)                                       # falling, all there, being eaten, gone
SLIDE = 16                                                   # the cushion lets go, two poses before it lands


def door_open(p):
    return OPEN.get(p, 1.0 if 6 <= p <= 24 else 0.0)


# ---- the sky

HEM = {True: [(-6, 31), (6, 28), (34, 17), (64, 12), (70, 12)],
       False: [(-6, 14), (6, 24), (16, 31), (30, 33.5), (44, 33), (56, 25), (70, 8)]}


def lights(f, p, art):
    """The aurora: one broad ribbon with a crisp violet hem, bright green just above it and fading upward."""
    t = 2 * math.pi * p / POSES
    tall = 23.0 if art else 15.0
    for x in range(N):
        hem = curve(HEM[art], x) + 1.5 * math.sin(2 * math.pi * x / 37 - t)
        fold = 0.5 + 0.5 * math.sin(2 * math.pi * x / 27 + 0.7 * math.sin(2 * math.pi * x / 50) - t)
        for y in range(0, 42):
            up = hem - y
            if up < -5:
                continue
            still = 1.0
            if not art:
                still = max(smoothstep((y - 26.5) / 3), smoothstep((10 - x) / 5), smoothstep((x - 54) / 5))
                if near_calm(x, y):
                    still = 0.0
            lean = 0.5 + 0.5 * math.sin(2 * math.pi * (x + 0.5 * y) / 27 + 0.7 * math.sin(2 * math.pi * x / 50) - t)
            if up < 0:
                s = (max(0, up + 5) / 5) ** 1.3 * 0.75
                f[(x, y)] = mix(f[(x, y)], '#7E52C0', still * round(9 * s * (.6 + .4 * fold)) / 9)
                continue
            a = max(0.0, 1 - up / tall) ** 1.25 * (0.62 + 0.38 * lean)
            a *= smoothstep((up + 1.5) / 2.5)
            level = round(16 * a) / 16
            c = shade('wp_lap_lights', 10 * level)
            c = mix(c, '#7A5CC0', 0.5 * smoothstep((1.6 - up) / 1.6))
            f[(x, y)] = mix(f[(x, y)], c, still * min(1, 2.6 * level))


STARS = {True: [(5, 4, .8), (14, 9, .5), (27, 3, .9), (43, 5, .6), (39, 1, .4), (41, 24, .9), (48, 20, .6), (50, 29, .7), (44, 32, .4), (24, 25, .6)],
         False: [(15, 2, .5), (8, 3, .7), (50, 1, .7), (33, 2, .4)]}


def sky(art):
    f = {}
    for y in range(N):
        for x in range(N):
            f[(x, y)] = pk.stops_colour(SKY[art], y)
    for x, y, a in STARS[art]:
        f[(x, y)] = mix(f[(x, y)], '#E8FFF0', a)
    return f


# ---- trees

def spruce(f, foot, tiers, bow, seed=0, tone=0.0, bare=None):
    """A narrow spruce under so much snow that its top bows over. tiers, from the foot up: (column, row, half width, how
    thick the snow lies, how many rows of needles show under it). bow: the top, as blobs of snow (column, row, radius) that
    climb, turn and hang down. bare: {(x, y): 0..1}, how much of the snow there is gone."""
    bx, by = foot
    for y in range(by - 5, by + 1):
        for x in (bx - 1, bx):
            put(f, x, y, '#1A1A2A')
    for i, (cx, y, w, thick, dark) in enumerate(tiers):
        for x in range(math.floor(cx - w), math.ceil(cx + w) + 1):
            u = (x - cx) / (w + .3)
            if abs(u) >= 1:
                continue
            sag = 1.6 * abs(u) ** 1.8 + 0.8 * (noise(x // 2, i, seed + 1) - .5)
            top = y - thick * (1 - abs(u) ** 2.6) ** .5 + sag * .6
            low = y + sag
            if abs(u) < .93:                                 # the needles, dark and ragged
                for yy in range(round(low), round(low + dark + 1.8 * noise(x, i, seed + 7) - 1.2 * u * u) + 1):
                    put(f, x, yy, fir((4.2 if u < -.1 else 2.2) + 1.8 * (noise(x, yy, seed) - .5) - .5 * (yy - low) + .4 * tone))
            for yy in range(round(top), round(low) + 1):
                s = 9.0 - 3.0 * smoothstep((u + .4) / 1.2) - 3.4 * smoothstep((yy - top - .6) / max(2.0, low - top)) + tone
                a = bare.get((x, yy), 0) if bare else 0
                put(f, x, yy, snow(s) if a <= 0 else mix(snow(s), fir(1.6 + 3.0 * noise(x // 2, yy, 13)), a))
    for x, y, r in bow[2:] or bow:                           # needles under the part that hangs over
        reach = r + 2.6
        for yy in range(math.floor(y), math.ceil(y + reach)):
            for xx in range(math.ceil(x - r + .6), math.floor(x + r - .6) + 1):
                if noise(xx, yy, seed + 5) > .35 or yy < y + reach - 1.2:
                    put(f, xx, yy, fir(3.4 if xx < x else 2.0))
    for x, y, r in bow:
        for yy in range(math.floor(y - r), math.ceil(y + r * .55) + 1):
            for xx in range(math.floor(x - r), math.ceil(x + r) + 1):
                d = math.hypot(xx - x, (yy - y) * 1.1)
                if d <= r:
                    put(f, xx, yy, snow(8.4 + tone - 1.5 * (xx - x) / r - 1.6 * (yy - y) / r))


def tree(art, which):
    """The three near spruces: (foot, tiers, bow)."""
    if which == 'right':
        low = [(57, 50, 9.5, 5, 2), (58, 43, 8.6, 5, 2), (57.5, 36, 7.6, 4.6, 2)]
        if art:
            return (57, 56), low + [(58, 29.5, 6.6, 4.4, 2), (58.5, 23, 5.6, 4.2, 2), (58.5, 17, 4.6, 4, 2)], [
                (58.4, 11.5, 3.5), (57.2, 8.2, 3.3), (54.6, 7.2, 2.8), (52.4, 8.8, 2.3), (51.2, 11.2, 1.7)]
        return (57, 56), low + [(59, 29.5, 5.4, 4.4, 2), (59.8, 23, 4.6, 4, 2), (60, 17, 3.8, 3.6, 2)], [
            (60.4, 11.5, 2.6), (60.4, 8, 2.2), (59, 5.4, 1.9), (57, 6, 1.5)]
    if which == 'left':
        if art:
            return (4, 47), [(3, 42, 8, 5, 2), (3, 35, 7.5, 4.6, 2), (2.5, 28, 6.6, 4.4, 2), (3, 21.5, 5.6, 4.2, 2), (3, 15.5, 4.6, 4, 2)], [
                (3.4, 10.4, 3.3), (4.4, 7.4, 3.0), (6.8, 6.8, 2.5), (8.8, 8.4, 2.0), (9.8, 10.6, 1.4)]
        return (3, 47), [(3, 42, 8, 5, 2), (2, 35, 7, 4.6, 2), (1.5, 28, 6, 4.4, 2), (1.5, 22, 5, 4, 2), (1.6, 16.5, 4, 3.6, 2)], [
            (2, 11.6, 2.6), (3.2, 8.6, 2.2), (5.4, 7.6, 1.8), (7, 9.2, 1.3)]
    if art:
        return (31, 40), [(31, 36, 4.8, 4, 1.4), (31.4, 31, 4.4, 3.8, 2), (32, 26, 3.8, 3.6, 2)], [
            (32.4, 21.4, 2.8), (33.6, 18.6, 2.4), (35.6, 18.2, 1.9), (37, 20, 1.4)]
    return (32, 40), [(32, 37.4, 4.2, 3.4, 1), (32, 33.6, 3.4, 3, 1)], [(32.4, 30.6, 2.0), (33.8, 30, 1.5)]


def put(f, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        f[(x, y)] = c


# ---- the ground

def bank(x):
    return 37.5 + 1.2 * math.sin(x / 7.0) - 1.6 * smoothstep((x - 36) / 20)


def far(f):
    for x in range(N):                                       # a low far wood
        top = 36.4 - 2.2 * noise(x // 3, 1, 41) - .8 * (x % 3 == 1) + .8 * math.sin(x / 9)
        for y in range(round(top), 42):
            f[(x, y)] = mix(fir(3.0), '#12505A', .35)
        if noise(x // 2, 1, 41) > .5:
            f[(x, round(top))] = snow(3.5)


def drift(x, y):
    """How light the snow is at a place, before any lamp: long soft folds under a green sky."""
    d = y - bank(x)
    roll = vnoise(x * 0.55 + 0.8 * y, y * 1.5 - 0.2 * x, 5.0, 17)
    s = 6.6 + 2.2 * (roll - 0.5) - 0.05 * d
    if d < 1:
        s += 1.4
    s -= 2.4 * smoothstep((x - 42) / 9) * smoothstep((y - 48) / 6) * smoothstep((70 - y) / 8)
    return s


DOOR = (17, 21, 39, 47)                                      # x0, x1, y0, y1


def lamp(x, y, w):
    """The light on the snow from the window, the lantern and the door, 0..1. w: how far the door is open."""
    a = 0.0
    if y >= 46:
        d = math.hypot((x - 9) / 8.5, (y - 48) / 5.0)
        a = 0.55 * max(0, 1 - d) ** .8
        d = math.hypot((x - 24) / 6.0, (y - 48) / 4.0)
        a = max(a, 0.45 * max(0, 1 - d))
        if w:
            j = y - 47
            left, right = 16.5 - 0.25 * j, 17.5 + 4 * w + (0.2 + 1.5 * w) * j
            edge = min(x - left, (right - x) / 1.4)
            a = max(a, smoothstep(edge / 2.5 + .3) * (1 - smoothstep((j - 4) / 14.0)) * (.35 + .6 * w))
    return a


def warm(c, a):
    """Snow under lamplight: teal through a dusty rose to gold."""
    a = round(a * 8) / 8
    if a <= 0:
        return c
    if a < .25:
        return mix(c, '#8E8C94', a * 2.4)
    return mix(mix(c, '#8E8C94', .6), shade('wp_lap_gold', 4 + 6 * a), smoothstep((a - .1) / .55))


def ground(f, w):
    for x in range(N):
        for y in range(round(bank(x)), N):
            f[(x, y)] = warm(snow(drift(x, y)), lamp(x, y, w))


# ---- the cabin

def cabin(f, w):
    x0, x1, y0, y1 = 3, 27, 37, 47
    for x in range(x0, x1 + 1):                              # logs
        for y in range(y0, y1 + 1):
            row = (y - y0) % 3
            s = [6.2, 4.8, 2.6][row] - 1.6 * smoothstep((x - 18) / 10) * 0
            near = max(0, 1 - math.hypot(x - 24, (y - 41)) / 5)
            c = red(min(9, s + 2.4 * near))
            if x in (x0, x0 + 1, x1 - 1, x1):
                c = ['#D8ECDC', '#C2DCD4', '#7FA8B0'][row] if x < x1 - 1 else ['#FFF0C8', '#F2D8AC', '#B09088'][row]
            f[(x, y)] = c
    for x in range(x0 + 1, x1):
        f[(x, y0)] = red(1.0)
    for x in range(x0, x1 + 1):                              # snow drifted against the foot
        if noise(x // 2, 8, 2) > .45:
            f[(x, y1)] = warm(snow(7), lamp(x, 48, w))
    for x in range(6, 13):                                   # the window, two panes
        for y in range(40, 46):
            inner = 7 <= x <= 11 and 41 <= y <= 44
            f[(x, y)] = '#E8F4E4' if not inner else '#FFE692' if y < 43 else '#FFC24E'
    for x in range(6, 13):
        f[(x, 45)] = snow(9)
    for y in range(41, 45):
        f[(9, y)] = '#C87A40'
    a, b, top, foot = DOOR
    for x in range(a - 1, b + 2):
        for y in range(top - 1, foot + 1):
            f[(x, y)] = '#DCEEDC'
    gap = round((b - a + 1) * w)
    for x in range(a, b + 1):
        for y in range(top, foot + 1):
            if x > b - gap:
                f[(x, y)] = '#FFE9A0' if y < 43 else '#FFCB62'
            else:
                f[(x, y)] = '#1E6A6A' if (x - a) % 2 else '#175058'
    if not gap:
        f[(b - 1, 43)] = '#FFD870'
    roof(f)
    for x, y, c in ((24, 40, '#2A1420'), (24, 41, '#FFD060'), (24, 42, '#FFF4C0'), (24, 43, '#2A1420'), (25, 41, '#FFB84C'), (25, 42, '#FFD060'),
                    (25, 40, '#2A1420'), (25, 43, '#2A1420'), (24, 39, '#2A1420')):
        f[(x, y)] = c


def roof(f):
    """A cushion of snow as thick as the walls are high, with a soft slope and a blue lip at the eave."""
    for x in range(5, 9):                                    # the chimney
        for y in range(24, 31):
            f[(x, y)] = '#6C6A7C' if x < 8 else '#46465E'
        f[(x, 24)] = f[(x, 23)] = snow(9 if x < 7 else 7)
    for y in range(27, 38):
        j = y - 27
        inset = [7, 5, 4, 3, 2, 1, 1, 0, 0, 0, 1][j]
        for x in range(inset, 31 - inset):
            u = x / 30
            s = 9.4 - 0.32 * j - 1.6 * u + .9 * (vnoise(x, y * 1.4, 5, 23) - .5)
            if j >= 8:
                s = 5.4 - 0.8 * (j - 8) - 1.0 * u
            if x >= 30 - inset - (j < 8):
                s = min(s, 5.0)
            f[(x, y)] = snow(s)
    for x in range(3, 28):                                   # the dark under the eave
        f[(x, 38)] = red(.6)


# ---- animals

REINDEER = {'a': '#2E1F2C', 'A': '#5A4040', 'R': '#8FA08E', 'r': '#806A62', 'm': '#64504E', 'd': '#463840', 'k': '#2A222E',
            'n': '#EADFC8', 'N': '#B4A898', 'h': '#75605A', 'e': '#120E18', 't': '#C9B8A4', 'w': '#F4FBEA', 'p': '#C4B8A6', 'f': '#2A222E'}
# facing right
BIG = ["....a...a.......",
       "...a...a...A....",
       "...a...a..A.....",
       "...aa.aa..A.A...",
       "....a..a..A.A...",
       "....aaa...AAA...",
       "......aaaaA.....",
       ".RRRRRRRnnhhh...",
       "wrrrrrrrnnhehht.",
       "wrrmrrrmnnnhhtt.",
       "wmmmmmmmnnn.....",
       ".mdmmmdmnN......",
       ".ddpppppd.......",
       ".d.kk.d.k.......",
       ".d..k.d.k.......",
       ".f..f.f.f......."]
BIG_EAT = ["................",
           "................",
           "................",
           "................",
           "............aa..",
           "...........aa...",
           "...........a..a.",
           ".RRRRRRR...a.aa.",
           "wrrrrrrrnn.aaa.A",
           "wrrmrrrmnnna..AA",
           "wmmmmmmmnnnnaAA.",
           ".mdmmmdmNnnhha..",
           ".ddpppppd.nhehh.",
           ".d.kk.d.k.hhhhtt",
           ".d..k.d.k....tt.",
           ".f..f.f.f......."]
COW = ["...a..a......",
       "...a.a..A....",
       "...aa...A....",
       "....aa..A.A..",
       ".....aa.AA...",
       "......aaA....",
       ".RRRRRRnhh...",
       "wrrrrrrnnehh.",
       "wrrmrrmnnnhtt",
       "wmmmmmmnnn...",
       ".mmmmdmnN....",
       ".dpppppd.....",
       ".d.kk.dk.....",
       ".d..k.d.k....",
       ".f..f.f.f...."]
COW_EAT = [".............",
           ".............",
           ".............",
           "..........aa.",
           ".........aa..",
           ".........a..a",
           ".RRRRRR..a.aa",
           "wrrrrrrnnaaa.",
           "wrrmrrmnnna..",
           "wmmmmmmnnnaAA",
           ".mmmmdmNnnhh.",
           ".dpppppd.hehh",
           ".d.kk.dk.hhtt",
           ".d..k.d.k..t.",
           ".f..f.f.f...."]
YOUNG_C = dict(REINDEER, R='#B4BA9C', r='#A88670', m='#8C6C5C', d='#664C4A', h='#9A7866')
YOUNG = {'stand': ["......a.a..",
                   "......a.a..",
                   ".......aa..",
                   ".RRRR.hhh..",
                   "wrrrrnnehh.",
                   "wrrrrnnhtt.",
                   ".mmmmnn....",
                   ".dpppd.....",
                   ".d.kd.k....",
                   ".d.kd.k....",
                   ".f.ff.f...."],
         'sniff': ["...........",
                   "...........",
                   "...........",
                   "......a.a..",
                   ".RRRR..aa..",
                   "wrrrrnnhhh.",
                   "wrrrrnnnehh",
                   ".mmmmnn.htt",
                   ".dpppd.....",
                   ".d.kd.k....",
                   ".f.ff.f...."],
         'leap': ["....a.a....",
                  "....a.a....",
                  ".....aa....",
                  "....hhhh...",
                  "wrRRwehh...",
                  ".rrrnnhtt..",
                  ".mrrrnn....",
                  ".mmppmd....",
                  "dd.k..kd...",
                  "d..k...kd..",
                  "f.f.....ff."]}
HARE_C = {'k': '#0C0C18', 'w': '#F6FFF0', 's': '#BFE4D4', 'S': '#82B4BC', 'e': '#0C0C18', 'c': '#7FA4AC', 'n': '#E89C94'}
HARE = {'sleep': [".......",
                  ".......",
                  ".......",
                  "..wwkk.",
                  ".wcwwws",
                  "wwwwwss",
                  ".wwwwsS"],
        'awake': ["..k.k..",
                  "..w.w..",
                  "..w.w..",
                  ".wwww..",
                  "wewwwws",
                  "wewwwss",
                  ".wwwwsS"]}


def animal(f, rows, legend, x, foot, flip=False, glow=0.0, shadow=True):
    rows = [r[::-1] for r in rows] if flip else rows
    y0 = foot - len(rows) + 1
    if shadow:
        feet = [i for i, ch in enumerate(rows[-1]) if ch != '.']
        for i in range(min(feet) - 1, max(feet) + 2):
            q = (x + i, foot + 1)
            if q in f:
                f[q] = mix(f[q], '#1B4660', .45)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                c = legend[ch]
                if glow and ch in 'RrmnNpht':
                    c = mix(c, '#FFC870', glow * (.6 if ch in 'RnN' else .35))
                put(f, x + i, y0 + j, c)


PERSON_C = {'H': '#8C5AA8', 'h': '#B488C8', 'f': '#E8A878', 'e': '#2A1420', 'g': '#3C9A58', 'G': '#22683E', 'b': '#8CA8C4', 'B': '#50688C',
            'l': '#2A2438', 'm': '#C8C878', 'j': '#5C3A34'}
PERSON = {'door': ["..hH..", ".hHHH.", ".jfef.", ".jfff.", ".gggg.", "gggggG", "gggGgG", ".ggggB", ".gggbB", ".l.l.."],
          'tip': ["..hH....", ".hHHH...", ".jfef...", ".jfff...", ".ggggGG.", "ggggGGbB", "gggg..Bb", ".ggg...m", ".gggG...", ".l.l...."]}


def person(f, p, w):
    """Out of the door, the bucket emptied, a small laugh, and in again."""
    if not 4 <= p <= 26:
        return
    what, x, foot, flip = 'door', 16, 48, False
    if p == 7 or p == 23:
        x, foot, flip = 16, 49, p == 23
    elif 8 <= p <= 22:
        x, foot = 18, 50
        if p in (9, 10, 11):
            what = 'tip'
    elif p > 23:
        flip = True
    if p in (19, 21):
        foot -= 1                                            # the laugh
    a, b, top, low = DOOR
    gap = round((b - a + 1) * w)
    rows = PERSON[what]
    own = {}
    animal(own, rows, PERSON_C, x, foot, flip, shadow=False)
    if x > 16:
        for i in range(0, 8):
            q = (x + i, 51)
            f[q] = mix(f[q], '#6A5060', .5)
    for (px, py), c in own.items():
        if x > 16 or (b - gap < px <= b and top <= py):
            f[(px, py)] = c


def moss(f, p):
    """Pale reindeer moss, in a long heap that the two big ones eat down."""
    a, b, c, d = MOSS
    if p < a or p >= d:
        return
    full = .55 if p == a else 1 - .9 * smoothstep((p - c) / (d - c))
    if p == a:
        for x, y in ((26, 51), (26, 53), (27, 54), (26, 55)):
            f[(x, y)] = '#C8C878'
    for cx, foot, half, high in ((32, 56, 3.4, 2.6), (22.5, 61, 4.4, 3.4), (27, 59, 5.4, 4.6)):
        for x in range(math.ceil(cx - half), math.floor(cx + half) + 1):
            u = (x - cx) / half
            h = round((high * (1 - u * u) ** .5 + 1.3 * (noise(x, foot, 5) - .4)) * full)
            for j in range(h):
                s = noise(x, foot - j, 11) + .5 * (j == h - 1) - .25 * (u > .4)
                put(f, x, foot - j, '#F0EBB0' if s > .95 else '#C6C07C' if s > .35 else '#8E9460')


def ears(f, x, y, way):
    """Two black tips, way: -1, 0 or 1."""
    for i in (0, 3):
        for j, c in enumerate(('w', 'w', 'k', 'k')):
            put(f, x + i + way * (j > 1), y - j, HARE_C[c])


def heap(f, cx, foot, half, high, tone=9.0):
    """A soft mound of new snow."""
    for x in range(math.floor(cx - half), math.ceil(cx + half) + 1):
        u = (x - cx) / half
        if abs(u) >= 1:
            continue
        top = foot - high * (1 - abs(u) ** 2.2) ** .7 + .5 * (noise(x, 5, 6) - .5)
        for y in range(round(top), foot + 1):
            put(f, x, y, snow(tone - 2.0 * smoothstep((u + .2) / 1.1) - 2.6 * (y - top) / max(2, high)))


HX, HF = 51, 61                                              # the hare's place


def hare(f, p):
    """Asleep, awake, buried, two ears on their way, and home again."""
    if p >= 30 or p < 14:
        animal(f, HARE['sleep'], HARE_C, HX, HF)
    elif p < 18:
        animal(f, HARE['awake'], HARE_C, HX, HF)
    elif p < 23:
        heap(f, HX + 3, HF, 7, 4)
    else:
        left = {23: .8, 24: .65, 25: .5, 26: .35, 27: .2}.get(p, 0)
        if left:
            heap(f, HX + 3, HF, 7 * (.6 + .4 * left), 4 * left, 8.4)
        if p < 26:
            x = {23: HX + 5, 24: HX + 8, 25: HX + 11}[p]
            heap(f, x + 1.5, HF - 1, 3.6, 2.4)
            ears(f, x, HF - 3 - (p == 24), 1)
        if p in (28, 29):
            animal(f, HARE['awake'], HARE_C, {28: 59, 29: 55}[p], HF - (p == 28))


def gone(p, art):
    """How much of the fallen cushion is still missing from the spruce, per pixel."""
    if p < SLIDE:
        return None
    grown = max(0, (p - 20) / 10)
    out = {}
    for x in range(49, 57):
        for y in range(37, 46):
            a = 1 - smoothstep((1.4 * grown - .9 * vnoise(x, y, 2.0, 82)) / .5)
            if a > 0 and (p > SLIDE or y < 41):
                out[(x, y)] = round(4 * a) / 4
    return out


def falling(f, p):
    """The cushion of snow on its way down."""
    for q, cy, half in ((SLIDE, 43, 5.0), (SLIDE + 1, 51, 6.0)):
        if p != q:
            continue
        for x in range(46, N):                               # broad and flat, with a ragged top and a rounded foot
            u = (x - 53.4) / half
            if abs(u) < 1:
                top, low = cy + .8 - 3.0 * (1 - u * u) ** .6 - 1.4 * noise(x // 2, q, 64), cy + 2.8 * (1 - abs(u) ** 2.5) ** .5
                for y in range(round(top), round(low) + 1):
                    put(f, x, y, snow(9.4 - 2.6 * smoothstep((y - cy + 1) / 4) - 1.2 * smoothstep(u)))
        for x, y in ((47, -4), (58, -5), (52, -6)):
            put(f, x, cy + y, snow(8))
            put(f, x + 1, cy + y, snow(6.5))
    if SLIDE + 2 <= p < SLIDE + 6:                            # powder
        t = p - SLIDE - 2
        for x in range(43, N):
            for y in range(48, 63):
                d = math.hypot((x - 54) / (7 + 1.4 * t), (y - 58 + t) / (4 + .8 * t))
                a = (.6 - .15 * t) * smoothstep((1.1 - d - .5 * vnoise(x, y + t, 2.4, 61)) / .5)
                if a > 0:
                    f[(x, y)] = mix(f[(x, y)], '#D6F8E4', round(6 * a) / 6)


def young(f, p, w):
    """The youngest: to the lump of snow, nose on it, and off again with all four legs spread."""
    what, x, up = 'stand', 36, 0
    if p in (10, 11, 12):
        x = {10: 37, 11: 38, 12: 40}[p]
        what = 'sniff' if p == 12 else 'stand'
    elif 13 <= p < 16:
        what, x = 'sniff', 41
    elif p == 16:
        what, x, up = 'leap', 38, 2
    elif 17 <= p < 20:
        what, x = 'leap', 36
    animal(f, YOUNG[what], YOUNG_C, x, 62 - up, glow=.35 * w * (x < 38), shadow=not up)


FLAKES = [["aa", "a."], ["aa"], [".a", "aa"], ["a"]]


def snowfall(f, p, art):
    """A few soft flakes down fixed, winding lines, one spacing a loop."""
    for i in range(7):
        near = i % 3 == 0
        x0, gap, ph = (i * 9.4 + 4 + 3 * noise(i, 1, 71)) % N, 28.0 if near else 19.0, noise(i, 2, 71)
        for j in range(-1, 5):
            y = (j + ph + p / POSES) * gap
            x = math.floor(x0 + 1.4 * math.sin(y / 7.0 + x0))
            a = (.75 if near else .45) * smoothstep((60 - y) / 8)
            if not art:
                a *= smoothstep((y - 29) / 6.0)
            if a > 0.03 and y < N:
                cover = pk.part_cover(FLAKES[(i // 3 + j) % 3] if near else ["a"], {'a': '#E2FBEE'}, x, y)
                pk.lay_part(f, cover, a, keep=lambda u, v: (art or not near_calm(u, v)) and not (30 < u < 38 and 40 < v < 55))


def frame(k, art):
    p = pose(k)
    f = sky(art)
    lights(f, p, art)
    far(f)
    w = door_open(p)
    ground(f, w)
    spruce(f, *tree(art, 'mid'), 2, -1.0)
    snowfall(f, p, art)
    spruce(f, *tree(art, 'left'), 5, -.4)
    cabin(f, w)
    moss(f, p)
    person(f, p, w)
    spruce(f, *tree(art, 'right'), 8, 0.0, gone(p, art))
    eats = 11 <= p < 28
    animal(f, BIG_EAT if eats else BIG, REINDEER, 33, 53, flip=True, glow=.5 * w)
    hare(f, p)
    young(f, p, w)
    falling(f, p)
    if 18 <= p < 23:
        ears(f, HX + 1, HF - 4, {18: 0, 19: 0, 20: -1, 21: -1, 22: 1}[p])
    eats = 11 <= p < 26
    animal(f, COW_EAT if eats else COW, REINDEER, 7, 62, glow=.15 + .35 * w)
    return {q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}


def paint(v):
    frames = [frame(k, v.art) for k in range(v.n)]
    pk.press(v, frames, 'supper')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'lapland night': SKY[False][:3]}, background={'gradient': [SKY[False][0][1], SKY[False][-1][1]]})
    pk.finish(problems, code)
