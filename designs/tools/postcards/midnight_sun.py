"""midnight-sun: Midnight Sun, a design of Summer Postcards with no gallery date.

The picture. Midnight at the mouth of a long fjord, and the sun is still up: one large glowing disc, low between steep
headlands that stand in layers, plum nearest and pale peach farthest, with the last snow in their gullies. The sky goes
from tangerine and rose to a deep violet-blue, and a broad path of molten light lies on the water in level bars, over
dark teal. On a near point of rock at the right is a small dark red cabin with a turf roof, one lit window and a thin
line of smoke. Two friends sit on its short jetty with their feet hanging down and mugs beside them, and a rowing boat is
tied at the end. The fjord and the cabin are our own.

The loop, 48 frames at 200 ms (9.6 s). The sun comes out from behind the left headland, rolls along the horizon to the
right and sinks until a row or two of sky is left under it. Then it is midnight: the gold deepens to rose and violet, the
window seems brighter, one friend points, and two small sea birds cross low over the water. The sun climbs, the gold
comes back, and it goes behind the right headland.

The join. The sun takes one step of one column every two frames, so it crosses 24 columns in a loop, too few to hide all
of it behind a headland at each end. What still shows there sinks into the sky's own colours, and comes out of them on
the other side, while the glow passes softly from right to left. No two suns show at once.

Colour. The sky, the sun and its glow are steps of one ramp and the water and its light are steps of another. The glow is
some steps up and midnight some steps down, so the bands stay flat and no mix turns grey or khaki.

Flicker. Everything changes on even frames only. The bars of light lie still and the light moves over them, so a pixel
brightens once and dims once. The birds stay below the sun: two dark birds on the disc made a face.

The face. The clock has the still upper sky. The sun and all that changes lie below row 28 or in the side columns. The
art version has the sun larger and higher, the headlands nearly to the top, two thin clouds and the whole sky's bands.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, smoothstep, vnoise  # noqa: E402
from PIL import Image  # noqa: E402

SLUG = 'midnight-sun'
META = {"title": "Midnight Sun", "category": "nature",
        "description": "The sun rolls along the mouth of a fjord at midnight, almost touches the sea and climbs "
                       "again, as two friends watch from a cabin's jetty. #fjord #midnightsun #pixelart"}
TEXT = ('#FFF8E0', '#FFDC7C')               # the light pair, for a deep sky

# One ramp holds the whole sky and another the whole water, each from deep to bright. Every light in the picture is a
# step up its ramp and the midnight is a few steps down, so nothing is ever mixed into mud and the bands stay flat.
SKY = pk.make_ramp(['#28296C', '#3A2E7C', '#573486', '#833F86', '#B64C7E', '#DF626E', '#F67F58', '#FF9C4A', '#FFB850',
                    '#FFD26C', '#FFE38C', '#FFEFA8', '#FFF6C4'], 49)
WATER = pk.make_ramp(['#0B3446', '#134A58', '#2C5A6C', '#5D5C80', '#985E80', '#CE6A72', '#F38A54', '#FFB050', '#FFD26C',
                      '#FFECAC'], 37)


def tongues(starts):
    """Snow left in the gullies: from each (column, row) down by letters, two pixels wide where it starts."""
    out = set()
    for x, y, way in starts:
        for i, c in enumerate(way):
            out |= {(x, y)} | ({(x + 1, y)} if i < 2 else set())
            x, y = x + (c == 'r') - (c == 'l'), y + 1
    return out


ART = dict(
    H=41, r=10.0, ends=24, low=29, x0=20, rock=54, birds=40,
    snow=tongues([(6, 5, 'lldldldd'), (14, 9, 'dldldd'), (49, 12, 'ddrdrd'), (59, 18, 'drdrddr')]),
    clouds=[(37, 6, 8, 4), (27, 10, 5, 4)],
    sky=[(0, 0), (10, 5), (20, 12), (30, 20), (41, 27)],
    # each headland, farthest first: its foot's row, its skyline on each side as (column, row), and the ridge that runs
    # down from its summit on each side: its slope towards the sun is light, the other in shade
    land=[(41, [(0, 27), (15, 27), (18, 24), (21, 27), (23, 31), (25, 36), (28, 41)],
           [(35, 41), (38, 37), (41, 34), (43, 29), (46, 32), (52, 28), (63, 28)],
           [[(18, 24), (19, 32), (22, 41)], [(43, 29), (42, 36), (39, 41)]]),
          (42, [(0, 14), (7, 12), (12, 6), (14, 8), (16, 13), (19, 15), (20, 22), (21, 28), (22, 35), (24, 42)],
           [(39, 42), (41, 37), (42, 29), (42.6, 22), (44, 17), (45, 13), (49, 9), (52, 13), (56, 12), (63, 16)],
           [[(12, 6), (14, 13), (13, 19), (17, 27), (17, 34), (20, 42)],
            [(49, 9), (48, 16), (49, 22), (45, 29), (46, 35), (43, 42)]]),
          (44, [(0, 4), (4, 0), (7, 4), (9, 6), (10, 13), (12, 18), (13, 26), (15, 33), (16, 38), (20, 44)],
           [(45, 44), (48, 39), (50, 35), (51, 28), (54, 24), (55, 19), (58, 14), (60, 16), (63, 15)],
           [[(4, 0), (7, 8), (6, 15), (9, 22), (9, 30), (13, 37), (14, 44)],
            [(58, 14), (57, 21), (58, 27), (54, 33), (54, 38), (50, 44)]]),
          (47, [(0, 13), (2, 16), (3, 23), (5, 28), (6, 34), (9, 39), (11, 43), (16, 47)],
           [(52, 47), (55, 42), (57, 37), (60, 32), (63, 27)],
           [[(-2, 10), (0, 22), (2, 30), (2, 37), (6, 47)], [(66, 24), (62, 35), (61, 41), (57, 47)]])])
FACE = dict(
    H=46, r=7.5, ends=36, low=37, x0=20, rock=54, birds=45, clouds=[],
    snow=tongues([(4, 15, 'dldldd'), (59, 21, 'drdrd'), (51, 31, 'dlddld')]),
    sky=[(0, 0), (16, 4), (25, 10), (29, 14), (36, 21), (46, 27)],
    land=[(46, [(0, 36), (14, 36), (18, 34), (21, 37), (24, 42), (27, 46)],
           [(36, 46), (39, 43), (42, 40), (45, 37), (48, 38), (63, 36)],
           [[(18, 34), (20, 40), (22, 46)], [(45, 37), (43, 42), (41, 46)]]),
          (47, [(0, 27), (8, 28), (12, 28), (14, 28), (17, 31), (19, 33), (20, 38), (21, 42), (24, 47)],
           [(40, 47), (42, 43), (43, 37), (45, 34), (46, 30), (50, 28), (54, 28), (57, 24), (63, 27)],
           [[(14, 28), (17, 34), (16, 39), (20, 47)], [(50, 28), (48, 34), (49, 39), (44, 47)]]),
          (49, [(0, 14), (3, 12), (6, 17), (8, 19), (9, 27), (12, 32), (13, 37), (16, 42), (20, 49)],
           [(45, 49), (48, 44), (50, 40), (52, 34), (55, 30), (56, 25), (59, 18), (61, 20), (63, 19)],
           [[(3, 12), (6, 21), (6, 28), (10, 35), (10, 41), (14, 49)],
            [(59, 18), (57, 26), (58, 32), (54, 38), (54, 43), (50, 49)]]),
          (52, [(0, 22), (2, 25), (3, 31), (5, 35), (6, 41), (9, 45), (15, 52)],
           [(52, 52), (55, 47), (57, 42), (60, 37), (63, 31)],
           [[(-2, 20), (0, 31), (2, 38), (2, 43), (6, 52)], [(66, 28), (62, 40), (61, 45), (57, 52)]])])

# a headland's flat tones, farthest first: (its crag, its body, its haze at the foot), in gold light and at midnight
TONES = [(('#EE9A78', '#F6AA80', '#FFBE8C'), ('#CC7C90', '#D88A92', '#E89C94')),
         (('#B85070', '#C85C70', '#DE7872'), ('#8C4684', '#9C5086', '#B86488')),
         (('#78346A', '#863C6E', '#A04C72'), ('#58307A', '#663880', '#7C4684')),
         (('#3E2050', '#4A2658', '#5C3060'), ('#2E2054', '#38265E', '#482E66'))]


def along(pts, at):
    """The value of a line of (place, value) points at a place; its end values outside it."""
    if at <= pts[0][0]:
        return pts[0][1]
    for a, b in zip(pts, pts[1:]):
        if at <= b[0]:
            return a[1] + (b[1] - a[1]) * (at - a[0]) / (b[0] - a[0])
    return pts[-1][1]


def step(ramp, s):
    return ramp[max(0, min(len(ramp) - 1, round(s)))]


# ---- the story's times, all read on even frames

def midnight(k):
    return pk.hold(k, 48, (2, 19), (23, 42))


def sun_at(k, L):
    """The sun's middle at frame k, which may lie outside the loop: one column every two frames."""
    sink = math.cos(math.pi * (max(-4, min(42, k)) - 19) / 48) ** 2
    return L['x0'] + (k + 4) // 2 + 0.5, L['ends'] + round((L['low'] - L['ends']) * sink) + 0.5


def suns(k, L):
    """The places of the glow and its strength: near the join the next sun's rises as the last one's goes."""
    out = []
    for t in (k, k - 48, k + 48):
        w = smoothstep((t + 13) / 18) * (1 - smoothstep((t - 35) / 18))
        if w > 0:
            out.append((*sun_at(t, L), w))
    return out


# ---- sky and sun

def sky(f, k, L, art):
    """Paint the sky and return each pixel's step on its ramp."""
    d, r = midnight(k), L['r']
    glows, levels = suns(k, L), {}
    for y in range(L['H']):
        free = 1.0 if art else smoothstep((y - 27) / 7)
        for x in range(N):
            g = 0.0
            for sx, sy, w in glows:
                a = math.hypot((x + 0.5 - sx) * 0.8, (y + 0.5 - sy) * 1.1)
                g += w * max(0.0, 1 - max(0.0, a - r * 0.8) / 22) ** 1.7
            s = along(L['sky'], y) + free * (13 * min(1, g) - 7.5 * d * min(1, (y + 8) / 24))
            for cx, cy, half, up in L['clouds']:
                if abs(y - cy) < 1 and abs(x - cx) <= half or y == cy + 1 and abs(x - cx - 1) <= half * 0.45:
                    s += up
            levels[(x, y)] = min(36, s)
            f[(x, y)] = step(SKY, levels[(x, y)])
    return levels


def sun(f, k, L, levels):
    """The disc, a few steps up the sky's ramp; near the join it sinks into the sky behind it."""
    k = k - 48 if k > 43 else k                                # the next loop's sun, already on its way out
    seen = smoothstep((k + 6) / 12) * (1 - smoothstep((k - 33) / 11))      # 0 is the sky's own colour
    sx, sy = sun_at(k, L)
    d, r = midnight(k), L['r']
    for y in range(int(sy - r) - 1, min(L['H'], int(sy + r) + 2)):
        for x in range(int(sx - r) - 1, int(sx + r) + 2):
            if math.hypot(x + 0.5 - sx, y + 0.5 - sy) <= r + 0.1:
                own = 48.5 - 9 * (y + 0.5 - sy + r) / (2 * r) - 8 * d
                s = levels[(x, y)] + (own - levels[(x, y)]) * seen
                f[(x, y)] = step(SKY, s)


# ---- the headlands

def land(f, k, L):
    """The headlands in flat tones, farthest first; each layer takes its steps to midnight at its own frames."""
    deep = midnight(k)
    for i, (foot, left, right, ridges) in enumerate(L['land']):
        d = max(0, min(6, math.floor(6 * deep + (0.2, 0.7, 0.45, 0.95)[i] * (0 < deep < 1) + (deep == 1)))) / 6
        crag, body, haze = (mix(a, b, d) for a, b in zip(*TONES[i]))
        rim, snow = mix(body, haze, 0.75), mix(haze, mix('#FFD8B0', '#D8A8C8', d), 0.6)
        for x in range(N):
            side, ridge, way = (left, ridges[0], 1) if x < 32 else (right, ridges[1], -1)
            if left[-1][0] < x < right[0][0]:
                continue
            top = round(along(side, x))
            for y in range(top, foot):
                off = way * (x - along([(b, a) for a, b in ridge], y))            # columns sunward of the ridge
                # gullies run down and away from the sun, across the slope; each block between two has a lit brow
                run = way * x + 0.62 * y + 2.2 * vnoise(x * 0.8, y * 0.5, 2.6, 13 + i * 7 + way)
                g = (run / (6.5 if i < 2 else 8.5) + 0.37 * i + (way < 0) * 0.5) % 1.0
                low = foot - 1 - y - 1.6 * vnoise(x, i, 3.0, 29)
                c = crag if off < 0 and g < 0.72 or off >= 0 and g < 0.3 else body
                if (x, y) in L['snow']:
                    c = snow
                if low < 5 and i < 3:
                    c = mix(c, haze, (0.85, 0.85, 0.6, 0.35, 0.2)[max(0, int(low))])
                if y == top or y < round(along(side, x + way)) and y < foot - 2:
                    c = rim if i else mix(body, haze, 0.5)
                f[(x, y)] = c


# ---- the fjord

def water(f, k, L):
    """Level bars that lie still, one row deep far off and two near us: the sun's light moves over them."""
    H, d = L['H'], midnight(k)
    above = {}
    for x in range(N):                                        # how far the land's dark reflection reaches down
        above[x] = 0
        for i, (foot, left, right, _) in enumerate(L['land']):
            if x <= left[-1][0] or x >= right[0][0]:
                above[x] = i + 1
    for y in range(H, N):
        t = (y - H) / (N - 1 - H)
        band = (y - H) if y - H < 6 else 6 + (y - H - 6) // 2
        for x in range(N):
            if f.get((x, y)) and any(y < ft and (x <= lf[-1][0] or x >= rt[0][0]) and
                                     y >= round(along(lf if x < 32 else rt, x)) for ft, lf, rt, _ in L['land']):
                continue
            n = vnoise(x + 37 * band, band * 9, 4.0 + 3 * t, 31)
            s = 16 - 15 * t ** 0.62 + 5 * (n - 0.5) - 2.0 * above[x] * (1 - t)
            for sx, _, w in suns(k, L):
                w = w ** 1.5
                half = L['r'] * (0.75 + 0.75 * t)
                e = max(0.0, 1 - (abs(x + 0.5 - sx) / (half * 1.7)) ** 2)
                gate = smoothstep((n - 0.30 - 0.14 * t + 0.5 * e) / 0.5)
                s += w * (30 - 5 * t) * e * gate
            s -= 4 * d * (1 - 0.5 * t)
            f[(x, y)] = step(WATER, s)


# ---- the near point: rock, cabin, jetty, boat and people

SHORE = [(43, 60), (45, 57), (48, 55), (52, 54), (58, 54), (63, 52)]
BANK = [(43, 60), (47, 62), (53, 64), (63, 64)]

CABIN = ["..........ss....",
         "..........sc....",
         "....GGGGGGscgg..",
         "...GgggGgggggg..",
         "..GggtggggGgggt.",
         ".Gggggtgggggggtt",
         ".nnnnnnnnnnnnnnn",
         "..rRrrRrrRrrRrq.",
         "..RWWWrRddRrrRq.",
         "..rWWWRrddrRrrq.",
         "..RrrRrrddRrrRq.",
         "..kkkkkkkkkkkkk."]
CABIN_INK = {'s': '#8C7488', 'c': '#54405E', 'G': '#E8C060', 'g': '#5E7A42', 't': '#3E5C40', 'n': '#2E1830',
             'r': '#A82C34', 'R': '#8C2030', 'q': '#5E1830', 'd': '#3A1428', 'k': '#4A4058'}
FRIEND = [".hh.",
          ".hh.",
          "bbb.",
          "bbbm",
          "Bbb."]
# the rocks of the point: (column, row, how small)
STONES = [(46, 59, 1.2), (49, 57, 1.0), (54, 59, 0.9), (50, 62, 1.1), (60, 57, 0.9), (57, 63, 1.0), (63, 61, 1.0),
          (56, 55, 1.3)]
BOAT = ["w..........",
        "ww.......ww",
        ".wiiiiiiww.",
        ".hwwwwwwwh.",
        "..hhhhhhh..",
        "...kkkkk..."]


def point(f, k, L):
    """The near rocks with the cabin, the jetty, the boat and the two friends; one points at midnight."""
    d = midnight(k)
    for x in range(SHORE[0][0], N):
        top = round(along(SHORE, x) + 0.8 * (noise(x, 4, 3) - 0.5))
        for y in range(top, min(N, round(along(BANK, x)))):
            near = sorted((math.hypot(x - a, (y - b) * 1.3) * w, a, b) for a, b, w in STONES)
            (d0, a, b), d1 = near[0], near[1][0]
            lit = (a - x) * 0.6 + (b - y) * 1.0
            c = '#2E2046' if d1 - d0 < 0.7 else '#8A5470' if lit > 1.5 else '#5A3A6C' if lit > -0.6 else '#402C58'
            if y == top:
                c = '#E09A62' if x < 48 else '#7C8A48' if x < 52 or x > 60 else '#4A6040'
            f[(x, y)] = c
    x0, y0 = 47, L['rock'] - len(CABIN)
    pk.sprite(f, x0, y0, CABIN, dict(CABIN_INK, W=mix('#FFC052', '#FFF2B4', d)))
    for x in (49, 50, 51, 52):
        f[(x, y0 + 12)] = mix(f[(x, y0 + 12)], '#FFB850', 0.2 + 0.5 * d)
    for x in range(30, 48):                                                        # the jetty
        f[(x, 57)] = '#D89A6C' if x % 4 else '#9A6460'
        f[(x, 58)] = '#4A2C48'
    for x in (30, 43):
        for y in (59, 60, 61):
            f[(x, y)] = '#3A2240'
    pk.sprite(f, 15, 57, BOAT, {'w': '#FFDCA4', 'i': '#4A1E3C', 'h': '#A83C48', 'k': '#16304A'})
    for x, y in ((26, 59), (27, 60), (28, 60), (29, 59)):                          # its rope, slack
        f[(x, y)] = '#A87470'
    for x0, hair, coat, fold, legs in ((32, '#24142C', '#2C4E96', '#1E3268', (3, 2)),
                                       (37, '#7A3024', '#C4383E', '#7C1E34', (2, 3))):
        pk.sprite(f, x0, 52, FRIEND, {'h': hair, 'b': coat, 'B': fold, 'm': '#FFF4DC'})
        for i, n in zip((0, 2), legs):
            for j in range(n):
                f[(x0 + i, 59 + j)] = '#A8645E' if j == n - 1 else '#5A4E84'
    if 14 <= k < 30:
        for q, c in (((32, 53), '#2C4E96'), ((31, 53), '#2C4E96'), ((30, 52), '#2C4E96'), ((29, 51), '#8A4238')):
            f[q] = c


def birds(f, k, L):
    """A pair of sea birds, low over the water and below the sun."""
    for dx, dy in ((0, 0), (-8, 3)):
        x = -6 + 3 * (k - 12) + dx
        for i, j in ((0, 0), (1, 0), (2, 1), (3, 1), (4, 0)):
            if 12 <= k and 0 <= x + i < N:
                f[(x + i, L['birds'] + dy + j)] = '#1E1238'


def smoke(f, k, L):
    y0 = L['rock'] - 13
    for j in range(14):
        y = y0 - j
        x = 57 + round(0.12 * j + 1.3 * math.sin(2 * math.pi * (j // 2 / 5 - k / 24)) * min(1, j / 5))
        if y >= 0 and x < N:
            f[(x, y)] = mix(f[(x, y)], '#E8C8D8', 0.55 * (1 - j / 14))


def frame(k, art):
    L, e, f = ART if art else FACE, k - k % 2, {}
    levels = sky(f, e, L, art)
    sun(f, e, L, levels)
    for y in range(L['H'], N):
        for x in range(N):
            f[(x, y)] = None
    land(f, e, L)
    water(f, e, L)
    birds(f, e, L)
    smoke(f, e, L)
    point(f, e, L)
    return f


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'fjord')


KEYS = [0, 8, 14, 20, 26, 33, 38, 44]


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


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={
        'midnight violet': [(y, step(SKY, along(FACE['sky'], y))) for y in range(30)]})
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
