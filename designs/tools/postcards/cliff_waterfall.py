"""cliff-waterfall: Waterfall to the Sea, a spare design of Summer Postcards (undated).

The picture. A clear, fresh summer morning on a high green coast, seen from across a cove. Dark basalt, laid down in
steps, drops into a jade sea, and its top is a rolling carpet of bright grass below a terraced green mountain. Three
small turf-roofed houses stand there with a few white sheep. A stream winds past them to the edge and leaps: one slender
white fall, straight down the dark rock into the sea. Over the water a second headland and a pointed stack fade into
blue haze. The sun is at the right. It is our own village and our own coast, drawn from no real view.

The loop, 48 frames at 200 ms (9.6 s). The fall streams and the swell breathes. From frame 10 a gust comes off the sea:
the lower half of the fall bends to the left, curls, and blows back up over the edge as a fine veil, and a short, soft
rainbow glows in it. Two sheep step away from the spray and one shakes itself. From frame 31 the wind drops, the veil
sinks back and the fall hangs straight again by frame 43.

The fall is a bundle of threads (`threads`), each a line that starts at the edge and turns with the wind by its own
amount: so the bundle hangs together in still air and fans out into a veil in the gust. What is drawn is how thickly the
threads lie on each pixel, averaged over five frames, so nothing jumps.

Flicker. The streaks are 16 px from one to the next and go down 2 px a frame, so they repeat six times a loop and a
pixel takes eight frames from light to light, in close tones. The sea, the surf and the sheep change on even frames only.

The face. The same coast seen from higher up: the mountain stands in the column at the left of the clock, the stack in
the one at the right, and the rest lies below row 28.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, rgb, hexc, shade, smoothstep, vnoise, near_calm  # noqa: E402

SLUG = 'cliff-waterfall'
FRAMES = pk.FRAMES
META = {"title": "Waterfall to the Sea", "category": "nature",
        "description": "A slender waterfall leaps from a green cliff straight into the sea, until a gust blows it back "
                       "up in a rainbow veil. #waterfall #ocean #pixelart"}

pk.register_ramps({name: pk.make_ramp(keys) for name, keys in {
    'sp_cliff_basalt': ['#10162C', '#262C46', '#474A62', '#7C7684', '#C4B4A4'],
    'sp_cliff_grass': ['#0E4440', '#1F6E44', '#4C9E3C', '#9CCE44', '#ECF48C'],
    'sp_cliff_sea': ['#123E5E', '#1E6480', '#33909A', '#74C2B8', '#DCF4E6']}.items()})

SKY = [(0, '#8CC6EE'), (10, '#A4D4F0'), (20, '#C0E2F2'), (30, '#DCEEF0'), (40, '#EEF4EA'), (63, '#EEF4EA')]
HAZE = '#BCDCEC'

# Each version's lines, as (column, row) corners: the mountain's ridge, the far edge of the green top, the cliff's edge,
# the waterline at its foot; the horizon's row; the fall's column; the houses and sheep; the rainbow's middle and radius.
ART = dict(horizon=23, fall=27, foot=57,
           ridge=[(0, 5), (4, 2), (9, 1), (14, 4), (19, 9), (25, 12), (32, 17), (40, 20)],
           back=[(0, 14), (10, 14), (20, 16), (30, 18), (40, 20), (48, 22)],
           lip=[(0, 32), (9, 30), (17, 28), (24, 26), (30, 26), (36, 24), (42, 22), (48, 22)],
           base=[(0, 62), (12, 60), (27, 57), (38, 54), (50, 50)], end=46,
           stream=[(21, 16), (22.5, 17.5), (20, 19.5), (22, 21), (27, 22.5), (27.5, 25.5)],
           houses=[('white', 9, 19), ('dark', 1, 22), ('small', 30, 21)],
           sheep=[(11, 26), (17, 25), (36, 21), (42, 20), (2, 29)], bow=(25.0, 56.0, 21.0))
FACE = dict(horizon=34, fall=27, foot=60,
            ridge=[(0, 12), (2, 14), (4, 18), (6, 20), (9, 26), (14, 29), (22, 31), (40, 33)],
            back=[(0, 24), (9, 27), (20, 29), (30, 30), (40, 32), (48, 34)],
            lip=[(0, 43), (9, 41), (17, 39), (24, 37), (30, 37), (36, 35), (42, 34), (48, 34)],
            base=[(0, 63), (12, 62), (27, 60), (38, 57), (50, 54)], end=46,
            stream=[(20, 29.6), (22, 31), (20, 32.6), (23, 33), (27, 34.5), (27.5, 36.5)],
            houses=[('dark', 1, 31), ('white', 9, 34)],
            sheep=[(12, 39), (18, 38), (34, 33), (39, 33), (2, 40)], bow=(25.0, 63.0, 18.0))


def line_of(points):
    """A line through (column, row) corners, as a function of the column."""
    xs, ys = zip(*points)
    return lambda x: float(np.interp(x, xs, ys))


# ---- the far shore and the sky

def far_shore(f, L, art):
    h = L['horizon']

    def land(points, air, seed, step):
        """A headland in the haze: green above, a rock face below it, lit on its right side."""
        top = line_of(points)
        for x in range(points[0][0], N):
            t = top(x)
            if x > points[-1][0]:
                break
            t = int(round(t))
            for y in range(t, h):
                u = (y - t) / max(1, h - t)
                rise = top(x + 1) - top(x - 1)                           # falling to the right: in the sun
                if u < 0.42 + 0.3 * (vnoise(x, 3, 2.2, seed) - 0.5):
                    c = shade('sp_cliff_grass', step + 1.1 * (rise > 0.4) - 1.2 * (rise < -0.4) + 1.2 * (vnoise(x + y, y, 2.0, seed) - .5))
                else:
                    c = shade('sp_cliff_basalt', 4.2 + 2.6 * (noise((x + y // 3) // 2, 2, seed) - 0.4) + 1.2 * (rise > 0.4))
                f[(x, y)] = mix(c, HAZE, air + 0.16 * u)
    if art:
        land([(50, 23), (54, 19), (57, 17), (60, 18), (63, 16)], 0.74, 5, 6.0)
        land([(38, 18), (42, 12), (45, 10), (48, 11), (50, 15), (52, 17), (53, 22), (54, 23)], 0.46, 9, 6.0)
        stack(f, 59, 9, h, 0.36)
    else:
        land([(48, 33), (52, 31), (57, 30), (63, 28)], 0.74, 5, 6.0)
        land([(38, 31), (43, 28), (47, 28), (51, 30), (54, 33), (55, 34)], 0.46, 9, 6.0)
        stack(f, 59, 20, h, 0.36)


# the sea stack, from its point down: its left side, the ridge between shade and sun, and its right side, with the
# shoulder that keeps it from looking like a spire
STACK = [(0, 0, 0), (0, 0, 1), (-1, 0, 1), (-1, 0, 2), (-1, 1, 2), (-2, 1, 2), (-2, 0, 5), (-2, 1, 5), (-3, 1, 5), (-3, 2, 6),
         (-3, 1, 6), (-4, 1, 6), (-4, 2, 7), (-4, 2, 7), (-5, 2, 7)]


def stack(f, cx, top, foot, air):
    """A pointed sea stack: a tooth of rock, steep to the land, with a grassy shoulder to seaward."""
    for d, (left, split, right) in enumerate(STACK[:foot + 1 - top]):
        for x in range(cx + left, min(N - 1, cx + right) + 1):
            c = shade('sp_cliff_basalt', 4.0 if x < cx + split else 6.4)
            if (d in (6, 7) and x > cx + 2) or (d > 9 and x > cx + right - 2):
                c = shade('sp_cliff_grass', 7.0)
            f[(x, top + d)] = mix(c, HAZE, air + 0.14 * d / len(STACK))


def cloud(f, x0, x1, y, seed):
    """A long thin cloud with a level foot, melting at its ends."""
    for x in range(max(0, x0), min(N, x1 + 1)):
        u = (x - x0) / (x1 - x0)
        high = 3.4 * math.sin(math.pi * u) ** 0.7 * (0.45 + 0.8 * vnoise(x, 5, 3.2, seed))
        for j in range(4):
            if j < high:
                f[(x, y - j)] = mix(f[(x, y - j)], '#FFFDF4', min(1, high - j) * (0.6 + 0.12 * j) * min(1, 3 * u, 3 - 3 * u))


# ---- our own cliff

def mountain(f, L):
    """The terraced mountain behind the village: green slopes, stepped by thin bands of dark rock."""
    ridge, back = line_of(L['ridge']), line_of(L['back'])
    for x in range(0, L['end']):
        t = int(round(ridge(x) + 0.8 * (vnoise(x, 1, 2.0, 61) - 0.5)))
        for y in range(t, int(back(x)) + 2):
            d = y - t
            slope = ridge(x + 1.5) - ridge(x - 1.5)
            gully = vnoise(x - 0.45 * d, y * 0.25, 2.4, 62)
            s = 5.6 + 0.5 * max(-1.5, min(2, slope)) + 3.0 * (gully - 0.5) - 0.06 * d
            c = shade('sp_cliff_grass', s + (0.9 if d == 0 else 0))
            step = (y + 0.35 * x + 1.4 * vnoise(x, 9, 5.0, 63)) % 5.2
            if d > 1 and step < 1.0 and noise(x // 3, int((y + 0.35 * x) // 5.2), 64) > 0.3:
                c = shade('sp_cliff_basalt', 3.6 + 2.5 * gully)
            f[(x, y)] = mix(c, HAZE, 0.24)


def grass(f, L):
    """The green top: rolling swells of grass, each with a sunlit crest and a soft, deep hollow."""
    back, lip = line_of(L['back']), line_of(L['lip'])
    for x in range(0, L['end'] + 1):
        for y in range(int(round(back(x))), int(round(lip(x))) + 1):
            u = (y - back(x)) / max(1, lip(x) - back(x))
            roll = (u * 2.6 + 0.10 * x + 0.5 * vnoise(x, y, 7.0, 71)) % 1.0
            s = 8.3 - 3.0 * roll + 1.0 * (vnoise(x * 0.6, y, 1.8, 72) - 0.5)
            f[(x, y)] = shade('sp_cliff_grass', s)


def rock(f, L):
    """The basalt face: upright slabs, broken into thick steps that run along the cliff, darkest behind the fall and
    lightest at the seaward end, with grass on some of the ledges."""
    lip, base = line_of(L['lip']), line_of(L['base'])
    steps = [0.0, 0.15, 0.33, 0.47, 0.66, 0.82, 1.05]
    edges, x, i = [], -3.0, 0
    while x < 60:
        edges.append(x)
        x += 2.8 + 3.4 * noise(i, 3, 81)
        i += 1
    for x in range(0, N):
        for y in range(int(round(lip(min(x, L['end'])))), N):
            top, foot = lip(min(x, L['end'])), base(min(x, 50))
            d = (y - top) / (foot - top)
            wob = 0.05 * (vnoise(x, 1, 4.0, 82) - 0.5) + 0.035 * (noise(x // 3, 7, 83) - 0.5)
            n = max(j for j, e in enumerate(steps) if e <= max(0, d + wob))
            side = L['end'] + [0.4, -1.2, 0.2, -0.8, 1.2, 3.2, 5.4][n] + 0.9 * (noise(y // 2, 2, 84) - 0.5)
            if x > side or y > foot + 1.2 * (vnoise(x, 3, 2.5, 85) - 0.5):
                continue
            into = (d + wob - steps[n]) * (foot - top)                  # rows below this step's ledge
            at = x + 3.4 * noise(n, 4, 86) + 0.05 * (y - top)
            j = max(i for i, e in enumerate(edges) if e <= at)
            u = (at - edges[j]) / ((edges[j + 1] if j + 1 < len(edges) else edges[j] + 4) - edges[j])
            s = 2.5 + (1.7 if u > 0.55 else 0.8 if u > 0.22 else -0.5) + 2.0 * (noise(j, n, 87) - 0.5)
            s += 1.6 if into < 1 and n else -1.1 if into > (steps[min(6, n + 1)] - steps[n]) * (foot - top) - 1.2 else 0
            s += 3.2 * smoothstep((x - 35 - 2 * noise(n, 1, 88)) / 11)           # the seaward end faces the sun
            s -= 2.0 * math.exp(-((x - L['fall'] + 1) / 6.5) ** 2)               # and the fall hangs in a shady bay
            s += 1.0 * smoothstep((14 - x) / 14)
            c = shade('sp_cliff_basalt', max(0.6, min(8.6, s)))
            if n and n < 5 and into < 1 + (noise(x, 1, 89) > 0.6) and noise(x // 4, n, 90) > 0.45 and abs(x - L['fall']) > 4:
                c = shade('sp_cliff_grass', 4.4 + 2.4 * smoothstep((x - 24) / 20) + 1.2 * noise(x, n, 91))
            f[(x, y)] = c
    for x in range(0, L['end'] + 1):                                    # turf hangs over the edge in unlike tongues
        t = int(round(lip(x)))
        hang = int(round(1.6 + 4.2 * (vnoise(x, 2, 1.6, 92) - 0.35)))
        for j in range(0, max(1, hang)):
            f[(x, t + j)] = shade('sp_cliff_grass', 8.4 - 3.2 * j / (hang + 0.5) - (2.0 if j else 0))


def stream(f, L):
    """The stream, a thread of sky winding down to the notch where it leaps."""
    pts = L['stream']
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for i in range(25):
            t = i / 24
            e = t * t * (3 - 2 * t)
            x, y = x0 + (x1 - x0) * e, y0 + (y1 - y0) * t
            wide = 1 if y < pts[0][1] + 3 else 2
            for j in range(wide):
                p = (int(round(x)) + j, int(round(y)))
                f[p] = '#E4F6F8' if j == 0 else '#9CD0E0'
    x, y = L['fall'], int(round(line_of(L['lip'])(L['fall'])))
    for i in (-2, 3):
        f[(x + i, y)] = shade('sp_cliff_basalt', 5)


HOUSES = {          # T t the turf roof, sunny and shaded; W w white boards, K k tarred ones; d door, o window, c chimney
    'white': ["....c...",
              "..TTTTT.",
              ".TTTTTTt",
              "tTTTTTtt",
              ".WWWWWW.",
              ".WoWWdW.",
              ".WWWWdW.",
              ".ssssss."],
    'dark':  [".....c..",
              "..TTTTT.",
              ".TTTTTTt",
              "tTTTTTtt",
              ".KKKKKK.",
              ".KoKKRK.",
              ".KKKKRK.",
              ".ssssss."],
    'small': [".TTT.",
              "TTTTt",
              ".RRK.",
              ".RRK.",
              ".sss."]}
HOUSE = {'T': '#C4DC58', 't': '#6E9C3C', 'W': '#FFFBF0', 'K': '#3A2E3C', 'o': '#86C4E0', 'd': '#34465E', 'R': '#C84838',
         's': '#A8A4A8', 'c': '#5A5260'}


def houses(f, L):
    for kind, x, y in L['houses']:
        rows = HOUSES[kind]
        w = len(rows[0])
        for i in range(w - 1):                                           # its shadow on the grass, away from the sun
            p = (x - 1 + i, y + 1)
            if p in f and p[0] >= 0:
                f[p] = mix(f[p], '#0E4440', 0.5)
        pk.sprite(f, x, y - len(rows) + 1, rows, HOUSE)


def still(art):
    L = ART if art else FACE
    f = {(x, y): pk.stops_colour(SKY, y) for y in range(N) for x in range(N)}
    if art:
        cloud(f, 24, 43, 6, 3)
        cloud(f, 44, 62, 3, 8)
    far_shore(f, L, art)
    front = {}
    mountain(front, L)
    grass(front, L)
    rock(front, L)
    stream(front, L)
    houses(front, L)
    return f, {p: c for p, c in front.items() if 0 <= p[0] < N and 0 <= p[1] < N}


# ---- the sea

def sea(f, k, L):
    """Slow swells: long crests that come in from the right, close together far off and wide apart near us, over a sea
    that goes from pale blue at the horizon to jade by the rocks."""
    h, base = L['horizon'], line_of(L['base'])
    u0 = 2 * math.pi * k / FRAMES
    for y in range(h, N):
        z = (y - h) / (N - 1 - h)
        for x in range(N):
            depth = 26 * math.log(1 + 2.2 * z)
            a = math.sin(depth * 1.25 - 0.055 * x + 2.2 * vnoise(x * 0.35, y * 0.8, 4.0, 21) - 2 * u0)
            b = math.sin(depth * 0.8 + 0.09 * x + 1.5 * vnoise(x * 0.4, y, 3.0, 22) + u0)
            s = 4.4 + (1.0 * a + 0.5 * b) * (0.35 + 0.65 * z) - 0.9 * z
            near = smoothstep(1 - abs(y - base(min(x, 50))) / 9) * smoothstep((58 - x) / 10)
            c = mix(shade('sp_cliff_sea', s + 1.1 * near), shade('sp_blue', s - 0.3), 0.42 * (1 - near))
            f[(x, y)] = mix(c, HAZE, 0.55 * (1 - z) ** 4)


def surf(f, k, L, splash):
    """White water along the cliff's foot: it climbs the rock a little and slides back, twice a loop, and a broader patch
    of foam lies where the fall comes down."""
    base = line_of(L['base'])
    for x in range(0, 58):
        foot = base(min(x, 50)) + 1.2 * (vnoise(x, 3, 2.5, 85) - 0.5) + (1.0 * (x - 50) / 3 if x > 50 else 0)
        wave = 0.5 + 0.5 * math.sin(2 * math.pi * (2 * k / FRAMES - x / 34))
        up = 0.4 + 1.7 * wave * (0.5 + 0.9 * vnoise(x, 1, 2.6, 31))
        down = 1.2 + 2.0 * (1 - wave) * (0.4 + vnoise(x, 2, 3.0, 32))
        ends = smoothstep((57 - x) / 7)
        pool = splash * max(0.0, 1 - ((x - L['fall'] - 0.5) / 7.0) ** 2)
        down += 2.4 * pool
        up += 1.1 * pool
        for y in range(int(foot - up - 1), min(N, int(foot + down + 2))):
            a = min(1.0, max(0.0, y - (foot - up) + 1)) * min(1.0, max(0.0, foot + down - y + 1))
            lace = vnoise(x, y, 1.9, 33)
            a *= ends * (1.0 if y <= foot + 0.6 else 1.05 - 0.75 * lace)
            if (x, y) in f and a > 0.05:
                f[(x, y)] = mix(f[(x, y)], '#FDFFFA' if lace < 0.6 or y <= foot else '#D4EEEA', min(1, a))


ROCKS = {True: [(55, 52, 2), (50, 53, 3)], False: [(55, 56, 2), (50, 57, 3)]}


def rocks(f, art):
    """Two low rocks off the point, awash."""
    for cx, y, r in ROCKS[art]:
        for x in range(cx - r, cx + r + 1):
            high = int(round(r * (1 - ((x - cx) / (r + 0.6)) ** 2) + 0.8 * noise(x, 4, r)))
            for j in range(high):
                f[(x, y - j)] = shade('sp_cliff_basalt', 2.6 + 2.8 * (x > cx) + 1.6 * (j == high - 1))
            f[(x, y + 1)] = mix('#F4FCF8', f[(x, y + 1)], 0.7 * abs(x - cx) / (r + 0.5))


# ---- the fall

def gust(k):
    return pk.hold(k, FRAMES, (9, 21), (30, 43))


THREADS = 41
FLOW = 16                 # px from one streak to the next


def threads(k, L):
    """How thickly the fall's threads lie at each pixel in frame k, and their streaks: two arrays (row, column)."""
    g = gust(k % FRAMES)
    top, foot = line_of(L['lip'])(L['fall']), L['foot']
    drop = foot - top
    thick, light = np.zeros((N + 24, N + 48)), np.zeros((N + 24, N + 48))
    for i in range(THREADS):
        v = 2 * i / (THREADS - 1) - 1                                   # -1 .. 1 across the fall
        feel = 0.62 + 0.5 * noise(i, 1, 41)                            # how far the wind turns this thread
        leave = (3 + 17 * noise(i, 4, 41) ** 1.3) * drop / 31                            # and how far down it lets go
        wav = 0.10 * math.sin(2 * math.pi * (2 * k / FRAMES + noise(i, 2, 41)))
        x, y = L['fall'] + 0.5 + 1.25 * v, top + 0.5
        length = drop + (30 * noise(i, 3, 41) + 4) * g
        s, ds = 0.0, 0.25
        while s < length:
            turn = g * feel * (1 + wav) * 2.9 * smoothstep((s - leave) / (20 * drop / 31))
            fan = 0.055 * v * smoothstep(s / 12)
            x += ds * (-math.sin(turn) + fan)
            y += ds * math.cos(turn)
            s += ds
            if turn < 0.2 and y > foot:
                break
            thin = 1 - 0.45 * g * smoothstep((s - leave) / 16)
            thin *= 1 - smoothstep((s - length + 12) / 12) * g
            px, py = int(math.floor(x)) + 24, int(math.floor(y)) + 12
            if 0 <= px < N + 48 and 0 <= py < N + 24:
                thick[py, px] += ds * thin
                off = 9 * noise(int((v + 1) * 2.4), 5, 41)
                light[py, px] += ds * thin * (0.5 + 0.5 * math.cos(2 * math.pi * ((s + off) / FLOW - 2 * k / FLOW)))
    return thick, light


def blur(a, r):
    """Average over a (2r+1)-wide square with a soft edge, as a veil has no hard grain."""
    for axis in (0, 1):
        a = (sum(np.roll(a, i, axis) * (r + 1 - abs(i)) for i in range(-r, r + 1))) / (r + 1) ** 2
    return a


def falls(L):
    """n frames of (cover 0..1, streak 0..1) for the panel: crisp near the edge, softer where the wind has it."""
    raw = [threads(k, L) for k in range(FRAMES)]
    out = []
    for k in range(FRAMES):
        g = gust(k)
        thick = sum(w * raw[(k + d) % FRAMES][0] for d, w in ((-2, 1), (-1, 2), (0, 3), (1, 2), (2, 1))) / 9
        bright = raw[k][1] / np.maximum(raw[k][0], 1e-6)
        soft = blur(thick, 2)
        rows = np.arange(N + 24)[:, None] - 12 - line_of(L['lip'])(L['fall'])
        aside = np.abs(np.arange(N + 48)[None, :] - 24 - L['fall'] - 0.5)
        t = np.maximum(np.clip((rows - 6) / 10, 0, 1) * g, np.clip((aside - 2.5) / 3, 0, 1) * smoothstep(3 * g))
        d = thick * (1 - t) + soft * t
        cover = 1 - np.exp(-d * (0.42 + 0.40 * t))
        out.append((cover[12:12 + N, 24:24 + N], bright[12:12 + N, 24:24 + N]))
    return out


# the veil over dark rock, thin to thick: kept exact in the colour fit, or it turns to grey smoke
MIST = [mix('#2A304C', mix('#7CCBF0', '#F2FCFF', min(1, 1.15 * i / 12)), i / 12) for i in range(1, 12)]
BOW = ['#FF9C9C', '#FFD08C', '#FFF4A0', '#A8ECB0', '#9CCCFF', '#CCB4FF']


def bow_strength(k):
    return pk.hold(k, FRAMES, (18, 25), (29, 36))


def spray(f, k, L, art, water):
    """The fall and its veil over the picture, and the rainbow in it."""
    cover, bright = water[k]
    top = line_of(L['lip'])(L['fall'])
    bx, by, br = L['bow']
    glow = bow_strength(k)
    g = gust(k)
    for y in range(int(top) - 14, N):
        for x in range(N):
            if not art and near_calm(x, y):
                continue
            a = cover[y, x]
            if not art and 10 <= x <= 54:
                a *= smoothstep((y - 27) / 4)                            # the veil melts before the clock's space
            even = a
            if x < L['fall'] - 1 and g > 0:                              # wisps that race up and inland with the wind
                along, across = 0.7 * (x + y) + 0.8 * k, 0.7 * (x - y)
                a *= 1 + g * (0.62 + 0.80 * vnoise(along * 0.45, across, 2.6, 58) - 1)
            if a < 0.04:
                continue
            c = mix(mix('#7CCBF0', '#F2FCFF', min(1, 1.15 * a)), mix('#B2D8EA', '#FFFFFC', 0.2 + 0.8 * bright[y, x]), smoothstep((a - 0.55) / 0.3))
            if y < line_of(L['lip'])(x) + 2:                              # over the grass: sunlit, and thicker
                c, a = '#FAFFFC', 1 - (1 - a) ** 1.45
            a = round(a * 16) / 16                                       # in held steps, to spare the palette
            f[(x, y)] = mix(f[(x, y)], c, min(0.97, a))
            if g > 0 and x < L['fall'] - 1 and y >= line_of(L['lip'])(x) + 2:       # where it is thick, no rock shows
                f[(x, y)] = mix(f[(x, y)], MIST[min(10, int(12 * a))], smoothstep((a - 0.2) / 0.3) * smoothstep(4 * g)
                              * smoothstep((line_of(L['base'])(x) - 1 - y) / 4))
            if glow > 0:
                d = br - math.hypot(x + 0.5 - bx, y + 0.5 - by)
                if 0 <= d < 6 and x < L['fall'] - 1:
                    f[(x, y)] = mix(f[(x, y)], BOW[int(d)], 0.62 * glow * smoothstep((even - 0.12) / 0.3) * smoothstep((by - y) / 8))


# ---- the sheep

SHEEP = {'left': [".WWW", "kWWW", ".l.l"], 'right': ["WWW.", "WWWk", "l.l."], 'graze': [".WWW", ".WWW", "kl.l"],
         'up': ["kWWW", ".WWW", ".l.l"], 'shake a': ["WWWk", "WWWW", ".l.l"], 'shake b': ["kWWW", "WWWW", ".l.l"]}
FLEECE = {'W': '#FFFDF2', 'k': '#3C3440', 'l': '#4A4A50'}
# from frame: (pose, columns moved, rows moved)
FLOCK = [[(0, 'graze', 0, 0), (14, 'up', 0, 0), (18, 'left', -1, 0), (20, 'left', -2, 0), (22, 'left', -4, 0), (24, 'shake a', -4, 0),
          (26, 'shake b', -4, 0), (28, 'shake a', -4, 0), (30, 'left', -4, 0), (36, 'right', -4, 0), (40, 'right', -2, 0), (42, 'right', -1, 0),
          (44, 'graze', 0, 0)],
         [(0, 'left', 0, 0), (16, 'left', -1, 0), (18, 'left', -2, 0), (20, 'left', -4, 0), (26, 'up', -4, 0), (34, 'left', -4, 0),
          (38, 'right', -3, 0), (40, 'right', -1, 0), (42, 'right', 0, 0), (46, 'left', 0, 0)],
         [(0, 'right', 0, 0)], [(0, 'graze', 0, 0), (12, 'left', 0, 0), (36, 'graze', 0, 0)], [(0, 'right', 0, 0)]]


def sheep(f, k, L):
    for (x, y), part in zip(L['sheep'], FLOCK):
        _, pose, dx, dy = [p for p in part if p[0] <= k][-1]
        pk.sprite(f, x + dx, y + dy - 2, SHEEP[pose], FLEECE)


def gull(f, k, L):
    """One gull wheeling slowly over the water, once round a loop."""
    a = 2 * math.pi * k / FRAMES
    x, y = int(round(56 + 3.6 * math.cos(a))), int(round(L['horizon'] + 11 + 3 * math.sin(a)))
    for i, j in ((-3, 0), (-2, -1), (-1, -1), (0, 0), (1, -1), (2, -1), (3, 0)):      # arched wings, so it is no smile
        if (x + i, y + j) in f:
            f[(x + i, y + j)] = '#FFFFFA' if j else '#B4CEDC'


# ---- composing

def compose(art):
    L = ART if art else FACE
    sky, front = still(art)
    water = falls(L)
    frames = []
    for k in range(FRAMES):
        e = k - k % 2
        f = dict(sky)
        under = dict(f)
        sea(f, e, L)
        for (x, y), c in under.items():                                # the far shore stands on the horizon
            if y < L['horizon']:
                f[(x, y)] = c
        f.update(front)
        surf(f, e, L, 1 - 0.9 * gust(e))
        rocks(f, art)
        gull(f, e, L)
        spray(f, k, L, art, water)
        sheep(f, e, L)                                                  # in front of the veil, or they vanish in it
        frames.append({p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N})
    return frames


def picture(f, scale=1):
    im = Image.new('RGB', (N, N))
    for p, c in f.items():
        im.putpixel(p, tuple(int(v) for v in rgb(c)))
    return im.resize((N * scale, N * scale), Image.NEAREST)


def paint(v):
    pk.press(v, compose(v.art), 'water')


KEYS = [0, 13, 17, 21, 25, 29, 36, 44]


def moments(slug):
    """Eight moments of each version, at 8x, and at 1x and 2x together."""
    for version in ('face', 'art'):
        fr = pk._frames(slug, version)
        ims = [Image.fromarray(fr[k].astype('uint8')) for k in KEYS]
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, im in enumerate(ims):
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        folder = os.path.join(pk.DESIGNS, slug)
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, skies={'clear morning': SKY},
                                 keep=[pk.stops_colour(SKY, y) for y in range(36)] + MIST)
    pk.review(SLUG, KEYS[::2])
    moments(SLUG)
    pk.finish(problems, code)
