"""alpine-viaduct: Mountain Railway, Winter Postcards (a spare idea, undated). Winter noon in a valley of our own in the
Alps. A curved viaduct of tall, slender arches in honey-coloured limestone comes out from behind a snowy bank on the left,
swings towards us and runs into a tunnel in a sheer rock face on the right. Its blue shadow lies on the snow of the gorge in
the same row of arches, beside a turquoise stream. Behind it stand fir woods in blue air and one great cream and blue peak.
A small ibex stands on a ledge beside the tunnel's mouth. There is no lettering, crest or flag anywhere.

The story, once a loop (48 frames at 200 ms): a red engine with three red carriages is in the middle of the bend (0). The sun
comes into the windows one carriage after the other, and the train slides engine first into the tunnel (3-17). A cushion of
snow drops off a fir (6-14). Powder blows out of the tunnel and sinks (16-30), and fine snow drifts along the parapet. The
ibex has watched it all. Snow from the rock above lands on its head (18-29), it shakes it off (30-35) and looks at the tunnel
with great reproach (36-44). The engine's light glows behind the bank (from about 24), and the next train comes round to where
the loop began.

How it is drawn: Line gives for each column of the panel the rail's row, the train's height there and how far along the line it
is, counted in train's heights, with the line turned away from us at both ends. The arches are drawn in those lengths, so they
narrow along the bend by themselves. solid() is the viaduct's front as a shape: the piers' thickness is that shape again, a
little to the right, and its shadow is that shape laid on the snow. The train is painted column by column, so a pixel sees the
same row of every carriage go by. A carriage takes four frames to pass, and its passengers are about as light as the glass, so
that nothing blinks. The cloud shadows, the stream and the ibex move on the shared beat of three frames.

The face keeps its sky still behind the clock: the train's roof stays at row 28 or below from x 10 to 54. The art version raises
the line ten rows on taller piers, and the peak fills the sky behind it."""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'alpine-viaduct'
FRAMES, SPEED = 48, 200
META = {"title": "Mountain Railway", "category": "nature",
        "description": "A red train crosses a curved stone viaduct through the snowy Alps and slips into its tunnel, while "
                       "an ibex looks on. #alps #train #pixelart"}
TEXT = ('#FFFFFF', '#FFF0B4')
SKY = [(0, '#1440A4'), (14, '#1E54B8'), (25, '#2C68C6'), (34, '#6CA6E2'), (46, '#C4E2F4'), (63, '#DCEEF6')]

pk.register_ramps({
    'wp_viaduct_sun': pk.make_ramp(['#8FA4DC', '#BCC6EA', '#E6DDE2', '#FFF0D6', '#FFFBEE']),
    'wp_viaduct_shade': pk.make_ramp(['#2C4894', '#4A70BE', '#7298DA', '#A2C0EC', '#D0E2F8']),
    'wp_viaduct_stone': pk.make_ramp(['#6A5468', '#9C7C74', '#CCA47C', '#EECB94', '#FFEBC0']),
    'wp_viaduct_cool': pk.make_ramp(['#1E2A5C', '#34467E', '#5468A0', '#7C90C0', '#AEBEE0']),
    'wp_viaduct_rock': pk.make_ramp(['#333A66', '#5C6088', '#9490A4', '#CDBFB4', '#FBEBD0']),
    'wp_viaduct_fir': pk.make_ramp(['#08203A', '#0E3448', '#1A5058', '#347468', '#6CA488']),
    'wp_viaduct_stream': pk.make_ramp(['#0C5C86', '#1488A8', '#2CB8C4', '#74DCD8', '#D4F8F0']),
})


def tone(ramp, step):
    return pk.shade(ramp, round(step * 2) / 2)


def arr(c):
    return np.array(rgb(c), float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def lay(im, px, dx=0, dy=0):
    for (x, y), c in px.items():
        put(im, x + dx, y + dy, c)


def cut(rows, legend, x0=0, y0=0):
    return {(x0 + i, y0 + j): legend[ch] for j, row in enumerate(rows) for i, ch in enumerate(row) if ch in legend}


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def poly(px, points, c):
    """Fill a polygon with a colour, or c(x, y)."""
    im = Image.new('1', (N, N))
    ImageDraw.Draw(im).polygon([tuple(p) for p in points], fill=1)
    for y, x in zip(*np.nonzero(np.array(im))):
        px[(int(x), int(y))] = c(int(x), int(y)) if callable(c) else c


# ---- the line: for each column the rail's row, the train's height in px, and how far along the line it is, in train's heights

RAIL = {False: [(-8, 47), (0, 44.6), (8, 42), (16, 39.6), (26, 37), (36, 35.4), (44, 35), (54, 35.6), (70, 37.5)],
        True: [(-8, 47), (0, 43), (8, 38.6), (16, 34.4), (26, 29.6), (36, 26), (44, 24.8), (54, 25.6), (70, 28)]}
TALL = {False: [(-8, 3.4), (0, 3.9), (8, 4.5), (16, 5.2), (26, 6.1), (36, 6.8), (44, 7.0), (54, 6.8), (70, 6.2)],
        True: [(-8, 3.6), (0, 4.2), (8, 5.0), (16, 6.1), (26, 7.5), (36, 8.6), (44, 9.0), (54, 8.7), (70, 8)]}
TURN = [(-8, .36), (2, .46), (10, .60), (20, .80), (30, .95), (40, 1.0), (48, .9), (56, .74), (70, .6)]   # how squarely the line lies to us
FOOT = {False: [(-8, 46), (6, 47.4), (16, 49), (26, 51.4), (36, 52.4), (42, 51.6), (48, 49), (54, 46), (70, 44)],
        True: [(-8, 47), (6, 48.4), (16, 50.4), (26, 52.6), (36, 53.4), (42, 52.4), (48, 49.5), (54, 46), (70, 44)]}


def curve(points, x):
    xs, ys = zip(*points)
    grid = np.arange(-20, 84)
    v = np.interp(grid, xs, ys)
    for _ in range(4):
        v = np.convolve(np.pad(v, 2, mode='edge'), np.ones(5) / 5, mode='valid')
    return np.interp(x, grid, v)


class Line:
    def __init__(self, art):
        self.x0 = -8
        x = np.arange(self.x0, 72)
        self.S = curve(TALL[art], x)
        self.R = curve(RAIL[art], x)
        turn = curve(TURN, x) * (1 if not art else .8)
        step = 1 / (self.S * turn)
        self.F = np.concatenate([[0], np.cumsum((step[1:] + step[:-1]) / 2)])
        self.F -= np.interp(0, x, self.F)
        self.rail = np.round(self.R).astype(int)
        self.roof = np.round(self.R - self.S).astype(int)
        self.foot = curve(FOOT[art], x)
        self.x = x

    def at(self, name, x):
        return float(np.interp(x, self.x, getattr(self, name)))

    def col(self, name, x):
        return getattr(self, name)[x - self.x0]


LINES = {art: Line(art) for art in (False, True)}
PITCH = 1.12            # from one pier to the next, in train's heights
FIRST = {False: .30, True: .42}
CROWN = .56             # the arches' tops below the rail
MOUTH = 52              # the tunnel's near jamb hides everything from this column on


def solid(L, art, x, y):
    """Whether the viaduct's front stands at (x, y), between its deck and the ground."""
    S, u = L.at('S', x), L.at('F', x)
    v = (y - L.at('R', x)) / S
    if v < CROWN:
        return True
    d = abs((u - FIRST[art]) % PITCH - PITCH / 2)       # from the middle of the opening
    half = .36 * PITCH - .016 * (v - CROWN)
    spring = CROWN + half
    if v < spring:
        return d * d + (spring - v) ** 2 > half * half
    return d > half


def viaduct(art):
    """The stone: {(x, y): colour}. Its piers have a thickness: the far edge lies a little to the right and lower."""
    L, px = LINES[art], {}
    for x in range(0, MOUTH + 1):
        r, S = int(L.col('rail', x)), L.col('S', x)
        foot = L.col('foot', x)
        back = .52 * S * np.interp(x, [0, 30, 54], [.40, .40, .30])
        for y in range(r, int(foot) + 2):
            g = noise(x // 2, y, 4) - .5
            if solid(L, art, x, y):
                s = 7.2 + 1.2 * g - .05 * max(0, y - r - 8)
                if y > r + CROWN * S and solid(L, art, x - 1, y) and not solid(L, art, x - 2, y):
                    s += .3
                if not solid(L, art, x - 1, y):
                    s += 1.3                                # the edge towards the sun
                elif not solid(L, art, x, y + 1):
                    s += 1.0                                # the ring of the arch
                c = tone('wp_viaduct_stone', s)
            else:
                side = None
                for t in (.25, .5, .75, 1):
                    if solid(L, art, x - back * t, y - .10 * S * t):
                        side = t
                        break
                if side is None:
                    continue
                c = tone('wp_viaduct_cool', 5.2 - 1.2 * side + .6 * g - .04 * (y - r))
            px[(x, y)] = c
        px[(x, r)] = tone('wp_viaduct_sun', 9.4 if noise(x // 2, 3, 2) > .3 else 8)       # snow on the parapet
        if S > 6.2 and noise(x // 3, 5, 8) > .5:
            px[(x, r + 1)] = tone('wp_viaduct_shade', 8)
        elif S > 5:
            px[(x, r + 1)] = tone('wp_viaduct_stone', 8.4)
        if S > 6.5:
            px[(x, r + 2)] = tone('wp_viaduct_stone', 4.6)
    return px


# ---- what lies behind and below

def snow(step, lit):
    return tone('wp_viaduct_sun' if lit else 'wp_viaduct_shade', step)


# the great peak, face by face: its skyline, then facets as (points, lit, step)
SKYLINE = {False: [(-3, 17), (0, 13), (2, 12), (3, 10), (5, 12), (6, 15), (8, 18), (9, 22), (11, 25), (14, 28), (17, 28), (21, 29),
                   (25, 31), (30, 32), (37, 33), (45, 34), (54, 35)],
           True: [(-3, 28), (2, 23), (5, 23), (9, 17), (12, 15), (15, 10), (19, 8), (22, 3), (24, 1), (26, 3), (28, 7), (31, 9),
                  (34, 14), (38, 16), (42, 20), (46, 21), (54, 27)]}
FACETS = {False: [([(3, 10), (4, 15), (3, 19), (6, 25), (5, 31), (9, 37), (10, 46), (54, 46), (54, 34), (30, 32), (21, 29), (11, 25), (8, 18)], 0, 4.6),
                  ([(5, 12), (7, 17), (8, 22), (6, 25), (4, 19), (4, 15)], 0, 3.0),
                  ([(14, 28), (20, 29), (19, 32), (22, 37), (14, 40), (12, 34)], 1, 8.6),
                  ([(25, 31), (30, 32), (29, 35), (33, 40), (25, 40), (23, 34)], 1, 8.0),
                  ([(37, 33), (43, 34), (42, 40), (36, 40)], 1, 7.6),
                  ([(0, 18), (1, 22), (0, 30), (3, 37), (-1, 40)], 0, 6.4)],
          True: [([(24, 1), (25, 6), (23, 10), (27, 16), (26, 21), (30, 28), (29, 46), (54, 46), (54, 27), (42, 20), (31, 9)], 0, 4.8),
                 ([(26, 3), (29, 8), (31, 13), (29, 19), (27, 16), (24, 10), (25, 6)], 0, 3.0),
                 ([(34, 14), (38, 16), (37, 21), (41, 28), (34, 32), (32, 22)], 1, 8.4),
                 ([(42, 20), (46, 21), (46, 26), (49, 32), (43, 32), (41, 25)], 1, 7.8),
                 ([(15, 10), (18, 14), (15, 19), (18, 26), (14, 33), (12, 44), (6, 44), (11, 31), (10, 23), (13, 16)], 0, 6.6),
                 ([(15, 10), (18, 14), (15, 19), (16, 22), (13, 20), (14, 15)], 0, 4.4),
                 ([(5, 23), (7, 27), (4, 33), (6, 40), (0, 44), (1, 33), (3, 28)], 0, 6.6),
                 ([(21, 12), (23, 15), (22, 21), (25, 27), (22, 33), (20, 25), (19, 18)], 1, 6.0)]}
# bare rock where the snow does not hold
CRAGS = {False: [[(4, 15), (6, 18), (6, 22), (5, 20)], [(1, 15), (2, 18), (1, 20)], [(8, 25), (10, 28), (9, 31)], [(21, 30), (22, 33), (21, 35)]],
         True: [[(22, 5), (23, 8), (21, 12), (20, 9)], [(26, 10), (28, 14), (28, 18), (26, 13)], [(13, 17), (14, 21), (12, 25), (12, 20)],
                [(33, 16), (34, 20), (33, 24), (32, 19)], [(4, 25), (5, 28), (3, 31)], [(41, 22), (42, 26), (41, 28)],
                [(20, 19), (21, 23), (19, 26)]]}


def peak(art):
    px = {}

    def face(lit, step):
        return lambda x, y: snow(step + 1.5 * (vnoise(x + (.5 if lit else -.5) * y, y * .3, 3.2, 5) - .5) + (.03 if lit else -.02) * (24 - y), lit)
    line = SKYLINE[art]
    poly(px, line + [(54, 50), (-3, 50)], face(1, 8.8))
    sky_line = set(px)
    for pts, lit, step in FACETS[art]:
        own = {}
        poly(own, pts, face(lit, step))
        px.update({q: c for q, c in own.items() if q in sky_line})
    for pts in CRAGS[art]:
        own = {}
        poly(own, pts, lambda x, y: tone('wp_viaduct_rock', 3.4 if noise(x, y, 6) > .3 else 4.6))
        px.update({q: mix(c, '#A8C4EC', .18) for q, c in own.items() if q in sky_line})
    return px


def slope_row(art, x):
    """The top of the far slope."""
    return (40 if art else 41.5) - 3.2 * math.cos((x - 8) / 9.5) - 1.5 * math.cos(x / 4.1)


def far_slope(art):
    """The gorge's far side, snow and fir woods in soft blue air: {(x, y): colour}."""
    px = {}
    for x in range(N):
        top = slope_row(art, x)
        for y in range(round(top), 60):
            d = y - top
            fold = vnoise(x + .5 * d, y * .6, 5, 21)
            c = snow(6.2 + 2.6 * fold - .12 * d, 0)
            if d < 1.5:
                c = snow(7.4, 1)
            px[(x, y)] = c
    for row in range(4):                                # ranks of small firs
        for i in range(26):
            x = i * 2.6 + 1.4 * noise(i, row, 31) + row
            if noise(i // 4, row, 33) < .5:
                continue
            xi = int(x)
            y = round(slope_row(art, x) + 3 + row * 3.6 + 2 * noise(i, row, 35))
            h = 3 + (noise(i, row, 37) > .4) + (row > 2)
            for j in range(h):
                for q in range(-(j // 2), j // 2 + 1):
                    c = tone('wp_viaduct_fir', 4.2 - .5 * j + (1.2 if q < 0 else 0))
                    if 0 <= xi + q < N:
                        px[(xi + q, y - h + j)] = mix(c, '#86A8DC', .5 - .05 * row)
    return px


def stream_at(art, y):
    """(middle, half width) of the stream at row y."""
    t = (y - 53) / 10
    return 31 - 13 * t + 3.2 * math.sin(t * 5), 1.6 + 4.2 * max(0, t) ** 1.2


def shadow_at(art, x, y):
    """Whether the viaduct's shadow lies on the ground at (x, y): the same arches, laid down to the right and towards us."""
    L = LINES[art]
    for i in range(0, 80):
        h = i * .5
        x0 = x - .20 * h
        if x0 < -6 or x0 > 60:
            break
        foot = L.at('foot', x0)
        if abs(foot + LENGTH[art] * h - y) <= .5 and foot - h >= L.at('R', x0) and solid(L, art, x0, foot - h):
            return True
    return False


LENGTH = {False: .52, True: .34}


def ground(art):
    """The gorge's near side: snow in thick folds, with the viaduct's shadow on it."""
    L, px = LINES[art], {}
    for x in range(N):
        foot = L.col('foot', x)
        for y in range(round(foot), N):
            d = y - foot
            roll = vnoise(x * .8 + y, y * 1.6 - x * .25, 5.5, 41)
            c = snow(7.0 + 2.8 * roll, 1)
            if shadow_at(art, x, y):
                c = snow(4.2 + 1.2 * roll, 0)
            elif d < 1:
                c = snow(7.6, 0)
            px[(x, y)] = c
    return px


def stream_cells(art):
    out = {}
    for y in range(51, N):
        m, w = stream_at(art, y)
        for x in range(N):
            if abs(x + .5 - m) <= w and y >= LINES[art].col('foot', x) - .5:
                out[(x, y)] = (x + .5 - m) / w
    return out


FIR = {'big': [".......W.......", ".......W.......", "......WWv......", "......GDK......", ".....WWWv......", "....WWWWvv.....",
               "....GGWvDDK....", "......GDDK.....", ".....WWWWv.....", "...WWWWWvvv....", "..GGWWWvDvvvD..", "....GGDDKKDDK..",
               "....WWWWWWvv...", "..WWWWWWvWvvv..", ".WWWWGWvvDvvvv.", ".GGGGDGDDKKDDDK", "...GGDDKKKDDK..", "..WWWWWWWWvvv..",
               "WWWWWWWvvWWvvvv", "GWWWGWvvDDvvvvD", ".GGGDGGDKKDDDKK", "...GGDDDKKKDD..", "......DKK......"],
       'mid': [".....W.....", ".....W.....", "....WWv....", "....GDK....", "...WWWv....", "..WWWvvv...", "..GGWDDvD..", "....GDKK...",
               "...WWWWv...", ".WWWWWvvvv.", ".GGWGDvvDDK", "...GDDKKD..", "..WWWWWvv..", "WWWWWWvvvvv", "GGWWGDDvvDK", "..GGDDKKDK.",
               "....DKK...."],
       'small': ["...W...", "...W...", "..WWv..", "..GDK..", ".WWWvv.", "WWWvvvv", "GGWDDvK", "..GDKK.", ".WWWWv.", "WWWWvvv",
                 "GGGDDDK", "..DKK.."]}
FIR_C = {'W': snow(9.2, 1), 'v': snow(6.8, 0), 'G': tone('wp_viaduct_fir', 5), 'D': tone('wp_viaduct_fir', 2.6), 'K': tone('wp_viaduct_fir', .8)}
# on the big fir: the cushion that slides off, and what is under it
CUSHION = [(9, 12), (10, 12), (11, 12), (9, 13), (10, 13), (11, 13), (12, 13), (10, 14), (11, 14), (12, 14), (13, 14)]


def fir(px, kind, x, foot, bare=False):
    """A dark fir under thick cushions of snow, x its trunk's column."""
    rows = FIR[kind]
    x0, y0 = x - len(rows[0]) // 2, foot - len(rows) + 1
    for q, c in cut(rows, FIR_C, x0, y0).items():
        put_px(px, *q, c)
    if bare:
        for i, j in CUSHION:
            put_px(px, x0 + i, y0 + j, FIR_C['G' if (i + j) % 3 else 'D'])


def put_px(px, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        px[(x, y)] = c


# ---- the cliff on the right, with the tunnel's mouth and the ledge



def cliff(art):
    px = {}

    def rock(s):
        return lambda x, y: tone('wp_viaduct_rock', s + .9 * (vnoise(x, y * .45, 2.2, 61) - .5))
    poly(px, EDGE[art], rock(7.6))
    body = set(px)
    for pts, s in FACES[art]:
        own = {}
        poly(own, pts, rock(s))
        px.update({q: c for q, c in own.items() if q in body})
    for pts in CRACKS[art]:
        for a, b in zip(pts, pts[1:]):
            for q in pk.line(*a, *b):
                if q in body:
                    px[q] = tone('wp_viaduct_rock', 1.8)
    for (x, y) in body:                                 # the edge towards the sun
        if (x - 1, y) not in body and x > 0 and y < 46:
            px[(x, y)] = tone('wp_viaduct_rock', 9.4)
    for x0, x1, y in LEDGES[art]:
        for x in range(x0, min(N - 1, x1) + 1):
            px[(x, y)] = snow(9.4 if x < x1 - 1 else 8, 1)
            if (x, y - 1) in px and x0 < x < x1 and noise(x // 2, y, 3) > .45 and y != LEDGES[art][0][2]:
                px[(x, y - 1)] = snow(9.4, 1)
            px[(x, y + 1)] = snow(6.4, 0) if noise(x, y, 9) > .4 else tone('wp_viaduct_rock', 2.4)
    m, H = (35, 9) if not art else (25, 11)             # the portal: a dressed ring of stone round the dark
    for y in range(m - H, m + 1):
        for x in range(45, 56):
            dx, dy = (x - 49.4) / 3.6, (y - (m - H + 4.2)) / 4.2
            r = math.hypot(dx, min(0, dy))
            if r < .86:
                px[(x, y)] = '#141838' if dx > -.5 else '#262C56'
            elif r < 1.33:
                px[(x, y)] = tone('wp_viaduct_stone', (9 if (x + y) % 3 else 7.4) if dx < .6 else 5.6)
    return px


EDGE = {False: [(58, -1), (57, 5), (59, 9), (57, 14), (55, 18), (55, 22), (51, 25), (46, 26), (45, 30), (46, 37), (48, 41), (47, 45),
                (45, 52), (64, 52), (64, -1)],
        True: [(52, -1), (53, 3), (50, 6), (51, 9), (47, 12), (45, 15), (45, 20), (46, 28), (48, 34), (47, 40), (45, 53), (64, 53), (64, -1)]}
FACES = {False: [([(61, -1), (64, -1), (64, 13), (61, 9)], 3.2), ([(59, 11), (62, 10), (64, 17), (60, 20), (57, 17)], 9),
                 ([(60, 20), (64, 17), (64, 27), (59, 26)], 4.4), ([(55, 22), (59, 21), (59, 27), (54, 27)], 8.6),
                 ([(54, 27), (64, 27), (64, 37), (54, 37)], 5.8),
                 ([(46, 37), (53, 37), (51, 45), (47, 52), (45, 52)], 8.6),
                 ([(53, 37), (57, 39), (56, 52), (48, 52), (51, 45)], 3.6), ([(57, 39), (64, 38), (64, 52), (56, 52)], 6.8)],
         True: [([(56, -1), (61, -1), (59, 8), (55, 11), (54, 5)], 3.4), ([(61, -1), (64, -1), (64, 11), (59, 8)], 8),
                ([(50, 6), (54, 5), (55, 12), (48, 13)], 9), ([(55, 12), (59, 9), (64, 11), (64, 27), (55, 27)], 5.8),
                ([(46, 28), (53, 27), (51, 36), (48, 43), (47, 36)], 8.8),
                ([(53, 27), (57, 29), (55, 42), (51, 47), (50, 40)], 3.6), ([(57, 29), (64, 28), (64, 46), (55, 46)], 7),
                ([(47, 44), (51, 40), (55, 46), (53, 53), (45, 53)], 6)]}
CRACKS = {False: [[(61, 1), (60, 5), (61, 9)], [(60, 20), (61, 24), (60, 26)], [(57, 40), (58, 45), (57, 49)]],
          True: [[(56, 1), (55, 5), (56, 10)], [(60, 3), (61, 7)], [(57, 30), (58, 36), (56, 42)], [(61, 33), (60, 38)]]}
LEDGES = {False: [(55, 63, 37), (47, 54, 26), (57, 60, 18), (59, 61, 9), (48, 51, 43)],
          True: [(55, 63, 27), (47, 54, 13), (57, 63, 10), (51, 54, 4), (48, 51, 38)]}


# ---- the train

CAR, ENGINE, CARS = 1.68, 1.56, 4
PACE = .42             # four frames to a carriage
NOSE = {art: LINES[art].at('F', 43) for art in LINES}           # where the nose is in frame 0
RED = {'r': '#E0262E', 'R': '#FF5246', 'd': '#A81834', 'c': '#FFF0C8', 'w': '#58A0DE', 's': '#7C8CB8', 'S': '#B4C4E0',
       'k': '#2A2444', 'g': '#6C1C3C', 'L': '#FFF6C0'}
WARM = '#FFC65C'
SIDES = {4: 'swrk', 5: 'swcrk', 6: 'sRwcrk', 7: 'sRwwcrk', 8: 'sRwwcrdk', 9: 'SsRwwcrdk', 10: 'SsRwwwcrdk'}
FOLK = [(1, .5, '#F49A34'), (2, .5, '#5CC06C'), (3, .5, '#F47C94')]


def nose(k, art):
    return NOSE[art] + PACE * (k if k < 24 else k - FRAMES)


def place(L, f, run):
    back = run - f
    if back < 0:
        return None
    if back < ENGINE:
        return 0, back / ENGINE
    back -= ENGINE
    n = int(back // CAR)
    return (n + 1, back % CAR / CAR) if n < CARS - 1 else None


def train(im, L, k, art, first=0):
    run = nose(k, art)
    for x in range(first, MOUTH + 1):
        S = L.col('S', x)
        r, top = int(L.col('rail', x)), int(L.col('roof', x))
        rows = SIDES[max(4, min(10, r - top))]
        for j, ch in enumerate(rows):
            y = r - len(rows) + j
            lean = .035 * (len(rows) - j) * max(0, 1 - abs(x - 36) / 26)    # it leans into the bend
            f = L.col('F', x) + lean
            at = place(L, f, run)
            if not at:
                continue
            car, u = at
            px = (L.col('F', x + 1) - L.col('F', x - 1)) / 2 / CAR      # one pixel, as a share of a carriage
            c = RED[ch]
            if car == 0:
                if j == 0 and (u < .16 or u > .94) or j == 1 and u < .07 and len(rows) > 5:
                    continue
                if ch == 'w':
                    c = RED['w'] if .16 < u < .16 + 2.6 * px and S > 5.4 else RED['R']
                if ch == 'r' and u < 1.2 * px:
                    c = RED['L']
                if ch == 'S':
                    continue
            else:
                gap = u < 1.02 * px
                if gap:
                    if j == 0 or ch == 'S':
                        continue
                    c = RED['g']
                elif ch == 'c' and car == CARS - 1 and u > 1 - px:
                    c = RED['r']
                elif ch == 'w':
                    if u < 2.02 * px or u > 1 - px and car < CARS - 1:   # the last one's glass runs to its end
                        c = RED['r']
                    else:
                        c = glass(catch(car, k))
                        for n, s, spot in FOLK:
                            if n == car and abs(u - s) < .75 * px and S > 5.4:
                                c = mix(spot, '#FFF4D0', .72 * catch(car, k))
            if x > MOUTH - 4:
                c = mix(c, '#141838', (.15, .35, .55, .75)[x - MOUTH + 3])
            put(im, x, y, c)


def glass(a):
    """Window glass from sky blue to sun gold, by way of a pale cream, so that it never goes grey."""
    return mix(RED['w'], '#D8ECF4', 2 * a) if a < .5 else mix('#D8ECF4', WARM, 2 * a - 1)


def catch(car, k):
    """How far the sun has come into a carriage's windows: one slow swell each, front to back."""
    t = (k + 6) % FRAMES - 4 * (car - 1)
    return .9 * math.sin(math.pi * t / 14) ** 2 if 0 < t < 14 else 0.0


# ---- the ibex

IBEX_C = {'h': '#4A3442', 'H': '#7C5C58', 'b': '#9C6440', 'B': '#C48C58', 'd': '#6C4038', 'w': '#F4DCB8', 'e': '#1C1430',
          'l': '#54343C', 's': '#FFFFFF', 'S': '#C4D8F4'}
BODY = ["..BBbbbd", "..wbbbbd", "..bd..bd", "..l...l."]
IBEX = {'watch': ["..hhh...", ".hh..h..", ".h....h.", ".BBb..h.", "BBeB....", "wBBbBBB."] + BODY,
        'cap': ["..hhh...", ".h...h..", ".ssss.h.", "ssssSSh.", "BBeB....", "wBBbBBB."] + BODY,
        'left': ["........", ".hhh....", "hh..h...", "hBBb.h..", "BBeB....", "wBBbBBB."] + BODY,
        'right': ["....hhh.", "...hh..h", "...h...h", "...BBb..", "..BBeB..", "..wBBBB."] + BODY,
        'glare': ["........", "..hhh...", ".hh..h..", ".h....h.", "ldBb..h.", "BeBBBBB."] + ["wBBBbbbd"] + BODY[1:]}
# the beat of three frames on which each pose begins
ACTS = [(0, 'watch'), (7, 'cap'), (10, 'left'), (11, 'right'), (12, 'glare'), (15, 'watch')]


def act(b):
    return [p for at, p in ACTS if at <= b][-1]


def ibex(im, k, art):
    """It watches the train. The puff shakes a cap of snow off the rock on to its head, and it knows whom to blame."""
    ledge, b = LEDGES[art][0][2], k // 3
    y0 = ledge - 10
    lay(im, cut(IBEX[act(b)], IBEX_C, 55, y0))
    top = LEDGES[art][2][2]
    if 18 <= k < 21:                                    # the cap on its way down
        y = round(top + 1 + (y0 - top - 1) * ((k - 17) / 4) ** 1.5)
        lay(im, cut([".ss.", "ssSS"], IBEX_C, 56, y))
    for born, x, y, vx, vy in SHAKEN:                   # and flying off
        t = k - born
        if 0 <= t < 5:
            put(im, round(x + vx * t), round(y0 + y + vy * t + .16 * t * t), '#FFFFFF', 1 - .12 * t)


SHAKEN = [(30, 56, -1, -.3, -.5), (31, 59, -1, .3, -.6), (33, 61, 0, .5, -.3), (34, 57, -1, -.2, -.6)]


# ---- all together

_STILL = {}


def still(art):
    back = {}
    for y in range(N):
        for x in range(N):
            back[(x, y)] = pk.sky_at(SKY, x, y)
    tops = peak(art)
    far = {**tops, **far_slope(art)}
    back.update(far)
    back.update(ground(art))
    water = stream_cells(art)
    stone = viaduct(art)
    front = {}
    front.update(cliff(art))
    return back, far, water, stone, front


FIRS = {False: [('mid', 8, 55), ('big', 1, 63), ('small', 55, 57), ('mid', 61, 62)],
        True: [('mid', 9, 57), ('big', 1, 63), ('small', 55, 57), ('mid', 61, 62)]}


KNOLL = {False: [(-1, 36), (2, 36), (5, 38), (7, 41), (8, 46), (11, 50), (13, 54), (-1, 60)],
         True: [(-1, 32), (2, 32), (5, 35), (6, 39), (7, 45), (10, 50), (12, 55), (-1, 60)]}


def knoll(px, art):
    """The snowy bank on the left, with firs on it, that the line comes out from behind."""
    own = {}
    poly(own, KNOLL[art], lambda x, y: snow(5.6 + 2 * vnoise(x + y * .4, y * .6, 4, 91), 0))
    for (x, y), c in own.items():
        px[(x, y)] = snow(9, 1) if (x, y - 1) not in own or (x, y - 2) not in own and x < 5 else c


def cloud(x, y, t):
    """A cloud's shadow, 0..1: large soft rounds that cross the far side once a loop."""
    out = 0.0
    for cx, cy, r in ((0, 36, 9), (9, 40, 8), (-6, 45, 8), (27, 22, 7), (34, 27, 8)):
        dx = (x - cx - t + 24 + .35 * (y - 36)) % 48 - 24
        out = max(out, 1 - math.hypot(dx, .8 * (y - cy)) / r)
    return smoothstep(out * 2.2)


def puff(im, k, art):
    """Snow powder that the train pushes out of the tunnel behind it: it billows, drifts back over the deck and sinks."""
    L = LINES[art]
    y0 = L.col('rail', MOUTH) - 3.5
    for born, dx, dy, r, live in PUFF:
        t = (k - born) / live
        if not 0 < t < 1:
            continue
        cx = 49.5 + dx * (1 - (1 - t) ** 2)
        cy = y0 + dy * math.sin(min(1, 2 * t) * math.pi / 2) + 7 * t * t
        rr = r * (.45 + .75 * t)
        a = min(1, 3.2 * t) * (1 - t) ** .8
        for y in range(28 if not art else 8, 52):
            for x in range(34, 55):
                d = math.hypot(x - cx, (y - cy) * 1.15) / rr
                if d < 1:
                    put(im, x, y, '#9CBCF0' if x > 47 else '#FFFDF4' if y < cy + .2 * rr else '#CFE0F6', 1.25 * a * min(1, (1 - d) * 2.2))


PUFF = [(16, -4, -1, 4.2, 12), (17, -8, -1.5, 5.0, 13), (18, -2, -3, 3.8, 11), (19, -12, 0, 4.2, 12), (20, -6, 1, 3.6, 11)]


def dust(im, k, art):
    """Fine snow that the wind takes along the parapet after the train."""
    L, mid = LINES[art], 4 + 2.0 * (k - 12)
    for x in range(6, 48):
        a = max(0, 1 - ((x - mid) / 11) ** 2)
        if a <= 0:
            continue
        r = int(L.col('rail', x))
        for j, w in ((-2, .30), (-1, .55), (1, .5), (2, .42), (3, .25)):
            put(im, x, r + j, '#F4F8FF', a * w * (.4 + .9 * vnoise(x + j, j, 2.2, 81)))


def lamp(im, k, art):
    """The engine's light, running ahead of it over the snow on the parapet."""
    L, run = LINES[art], nose(k, art)
    x = float(np.interp(run, L.F, L.x))
    if x > MOUTH + 4:
        return
    r = L.at('R', max(x, 4)) - 2
    near = min(1, max(0, (x + 8) / 6)) * (1 - .8 * smoothstep((x - 6) / 12))
    for yy in range(28, N) if not art else range(20, N):
        for xx in range(0, 34):
            d = math.hypot(xx - max(x, 3) - 2, (yy - r) * 1.2) / 6
            if d < 1:
                put(im, xx, yy, '#FFEEB0', near * .7 * (1 - d) ** 1.3)
    for xx in range(0, MOUTH):
        ahead = L.col('F', xx) - run
        if 0 < ahead < 1.6:
            put(im, xx, int(L.col('rail', xx)), '#FFE08A', .7 * (1 - ahead / 1.6))


def falling(im, k, art):
    """The cushion of snow that the fir lets go."""
    t = k - FALL
    if not 0 <= t < 9:
        return
    x0, y0 = 1 - 7, 63 - 22
    if t < 5:
        dy = round(.55 * t * (t + 1))
        for i, j in CUSHION:
            put(im, x0 + i + (t > 1), y0 + j + dy, '#FFFDF4' if j < 14 else '#B8D0F2', 1)
    if t >= 4:
        u = (t - 3) / 6
        for y in range(52, N):
            for x in range(0, 16):
                d = math.hypot(x - 6.5, (y - 61 + 2 * u) * 1.5) / (3 + 4 * u)
                if d < 1:
                    put(im, x, y, '#FFFDF4', (1 - d) * 1.5 * (1 - u))


FALL = 6


def frame(k, art):
    if art not in _STILL:
        _STILL[art] = still(art)
    back, far, water, stone, front = _STILL[art]
    im = np.zeros((N, N, 3))
    lay(im, back)
    b = beat(k)
    for (x, y) in far:                                  # cloud shadows, one step deep
        up = y - (28 if not art else 10)
        if up > 0:
            im[y, x] += (arr('#5A8CF0') - im[y, x]) * .36 * min(1, up / 5) * cloud(x, y, b * 1.5)
    for (x, y), q in water.items():
        shade_ = shadow_at(art, x, y)
        turn = math.sin(2 * math.pi * (b / 32 + y / 5.5 + .5 * vnoise(x, y * 2, 3, 72)))
        put(im, x, y, tone('wp_viaduct_stream', 5.2 + 1.6 * vnoise(x, y * 2, 3, 71) + 1.1 * turn - (2.2 if q < -.6 else 0)
                           - (1.8 if shade_ else 0)))
    train(im, LINES[art], k, art)
    lay(im, stone)
    lamp(im, k, art)
    dust(im, k, art)
    lay(im, front)
    train(im, LINES[art], k, art, 45)                   # past the far jamb and into the dark
    puff(im, k, art)
    px = {}
    knoll(px, art)
    for kind, x, foot in FIRS[art]:
        fir(px, kind, x, foot, kind == 'big' and FALL <= k < 40)
    lay(im, px)
    falling(im, k, art)
    ibex(im, k, art)
    return im


def steady(film):
    """Hold the few pixels that a moving edge would turn there, back and there again inside half a second."""
    weights = np.array([.299, .587, .114])
    luma = film @ weights
    for y, x in zip(*np.nonzero(np.ptp(luma, axis=0) >= 9)):
        for _ in range(40):
            tones, fast = film[:, y, x] @ weights, None
            for step in (9, 11, 13):
                turns = []
                for k in range(3 * FRAMES):             # three laps, so that a turn across the loop's join counts right
                    d = tones[k % FRAMES] - tones[(k - 1) % FRAMES]
                    if abs(d) >= step and (not turns or (turns[-1][1] > 0) != (d > 0)):
                        turns.append((k, d))
                fast = fast or next(((a[0], b[0], c[0]) for a, b, c in zip(turns, turns[1:], turns[2:])
                                     if c[0] - a[0] < 3 and a[0] >= FRAMES), None)
            if not fast:
                break
            a, b, c = fast
            for k in range(b, c) if c - b < b - a else range(a, b):
                film[k % FRAMES, y, x] = film[(k - 1) % FRAMES, y, x]
    return film


def paint(v):
    raw = np.stack([np.clip(frame(k, v.art), 0, 255).round() for k in range(FRAMES)])
    film = steady(raw.copy())
    print('art' if v.art else 'face', 'held:', int(np.any(film != raw, axis=3).sum()), 'pixel frames')
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film], 'story')


if __name__ == '__main__':
    keep = {pk.sky_at(SKY, 0, y) for y in range(0, 40, 2)} | {RED['r'], RED['R']}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'noon': SKY}, keep=keep)
    pk.finish(problems, code)
