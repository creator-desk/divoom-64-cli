"""carnaval-ice-palace: Ice Palace, a design of the Québec series.

The picture. The last of the blue hour over a snowy plain in Québec: a deep blue-violet sky with a band of rose low
down and a few last pink clouds, the old city's roofs and warm windows along its hill behind. In front of it stands one
palace built of big blocks of clear ice, seen whole: a central keep with an arched gateway, a tall square tower rising
from it, two smaller towers at the ends of a crenellated curtain wall. Every block is lit from within, a little
differently from its neighbours, with pale joints of packed snow between the courses and edges that catch the light,
so that the inner light shines through brighter in some blocks than in others. Around it on the snow stand snow
sculptures (a curling snow wave, a stack of carved blocks, a broad snow arch), and a frozen skating path curves across
the front under a row of warm lamps whose light lies on the ice in flat bars.

Something alive. Four tiny skaters in modern coats and toques glide along the path; one stops to twirl.

The story, once a loop (48 frames at 200 ms), told in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds. Frame 0: the palace glows blue and the skaters glide. A slow wave of violet
rises through the blocks, course by course, from the foot to the tower tops; pale teal follows it up, and the blue
settles back from the ground up (`stage`). Meanwhile the skaters glide by, the one in the yellow coat stops in front of
the gateway and twirls, then glides on; a few flakes drift and the lamps glow steadily. Everything is back where it
started at the join.

How it is drawn. `palace` builds two maps from plain boxes of blocks (`MASSES`): each pixel's step of light, and the
course of blocks it belongs to. `ice` turns a step and a stage of the wave into a colour from three ramps
(qc_icepalace_blue, _violet, _teal) brought near to one another in brightness, so the light changes its colour and
hardly its strength. Each skater moves on its own phase of the beat.

The face. The clock and the date sit on the still deep-blue sky. The tall tower stands in the right-hand column and a
small tower in the left; between them the keep's battlements stop at row 28, and nothing changes above row 28 between
x 10 and 54. The art version stands the tall tower on the keep in the middle and lights a few clouds.

Ramps: the series' qc_dusk, qc_snow, qc_window and qc_lamp (from dufferin_slide.py), and this design's qc_icepalace_*.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, noise, vnoise, smoothstep  # noqa: E402

SLUG = 'carnaval-ice-palace'
FRAMES, SPEED = 48, 200
META = {"title": "Ice Palace", "category": "creative",
        "description": "A palace of ice blocks glows blue, violet and teal on a snowy plain at nightfall, with snow "
                       "sculptures around it and skaters gliding by under warm lamps. #quebec #winter #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')


def luma(c):
    r, g, b = rgb(c)
    return .299 * r + .587 * g + .114 * b


def near_luma(c, want, share):
    """c brought `share` of the way to the luma `want`: darker by scaling, lighter by mixing with white."""
    have = luma(c)
    want = have + (want - have) * share
    if want <= have:
        return hexc([v * want / max(1, have) for v in rgb(c)])
    return mix(c, '#FFFFFF', (want - have) / (255 - have))


# ---- the Québec series' light (from dufferin_slide.py): blue-white snow, pink-gold dusk, warm window light

pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
})

# ---- this design's ice: the light inside the blocks, from a deep joint to the white of a lit edge

ICE_KEYS = {
    'blue':   ['#0E1858', '#1A3696', '#2862CC', '#5498EA', '#A4D0FA', '#EAF6FF'],
    'violet': ['#1A0E5A', '#40229A', '#7442CC', '#A47CEA', '#D2B8FA', '#F6EEFF'],
    'teal':   ['#062656', '#0C5486', '#168EAE', '#48C6CA', '#A2ECE2', '#EAFFFA'],
}
ICE = ['qc_icepalace_blue', 'qc_icepalace_violet', 'qc_icepalace_teal']
pk.register_ramps({f'qc_icepalace_{k}': pk.make_ramp([near_luma(c, luma(b), .6) for c, b in zip(v, ICE_KEYS['blue'])])
                   for k, v in ICE_KEYS.items()})
pk.register_ramps({
    # the frozen skating path: deep blue under the bank to a pale sheen
    'qc_icepalace_rink': pk.make_ramp(['#1A2470', '#2C4296', '#4C70BC', '#86A6DC', '#C6DAF4', '#F2F8FF']),
    # the old city on its hill: night stone and slate
    'qc_icepalace_city': pk.make_ramp(['#120E3A', '#1E1850', '#2C2462', '#3E3274', '#584688', '#7A64A0']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((arr(c) if isinstance(c, str) else c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


POSES = beat(FRAMES - 1) + 1          # 32


# ---- the wave of colour

def stage(p, course):
    """How far the wave has come at a course of blocks (0 the lowest): 0 blue, 1 violet, 2 teal, 3 blue again."""
    s = (smoothstep((p - 4 - .5 * course) / 4.5) + smoothstep((p - 10 - .5 * course) / 4.5)
         + smoothstep((p - 16 - .5 * course) / 4.5))
    return round(s * 4) / 4


def ice(s, step):
    s = s % 3
    i = int(s)
    t = s - i
    step = round(step)
    c = mix(ramp(ICE[i], step), ramp(ICE[(i + 1) % 3], step), t)
    g = luma(c)                    # half-way between two colours, keep it as clear as they are
    return hexc([max(0, min(255, g + (v - g) * (1 + .8 * t * (1 - t)))) for v in rgb(c)])


# ---- the sky

def sky_stops(art):
    d = [ramp('qc_dusk', s) for s in range(11)]
    if art:
        return [(0, d[0]), (14, d[1]), (22, d[2]), (27, d[3]), (31, d[4]), (34, d[5]), (37, d[6]), (63, d[6])]
    return [(0, d[0]), (12, d[1]), (24, d[2]), (29, d[3]), (32, d[4]), (35, d[5]), (38, d[6]), (63, d[6])]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def clouds(im, art):
    """A few last pink clouds low in the sky: thin, lit from below."""
    cl = ((14, 27, 11), (49, 25, 9), (31, 30, 13)) if art else ((4, 30, 7), (60, 27, 6), (34, 33, 12))
    for cx, cy, w in cl:
        for y in range(cy - 2, cy + 2):
            for x in range(int(cx - w), int(cx + w) + 1):
                u = ((x - cx) / w) ** 2 + ((y - cy + .5) / 1.4) ** 2 + .7 * (vnoise(x, y * 3, 3, 8) - .5)
                if u < 1 and 0 <= x < N:
                    put(im, x, y, ramp('qc_dusk', 6.6 if y >= cy else 5.0), .7)
    if art:
        for x, y in ((9, 4), (44, 7), (57, 3), (25, 11), (52, 15), (4, 16)):
            put(im, x, y, '#8C90D8', .6)


# ---- the old city on its hill behind

def city(im, art):
    """Roofs and walls of the old town along a hill that climbs to the right, slate and snow, with warm windows."""
    base = 39 if art else 41
    rnd = random.Random(5)
    x = -2
    houses = []
    while x < N:
        w = rnd.choice((4, 5, 5, 6, 7))
        hill = 4 + 5 * smoothstep((x - 20) / 40)
        h = hill + rnd.choice((1, 2, 2, 3))
        houses.append((x, w, h, rnd.random()))
        x += w + rnd.choice((0, 0, 1))
    tops = {}
    for x0, w, h, r in houses:
        wall = base - h
        roof = 2 if r < .6 else 1
        for x in range(x0, x0 + w):
            if not 0 <= x < N:
                continue
            u = abs(x + .5 - (x0 + w / 2)) / (w / 2)
            top = wall - (roof * (1 - u) + .2 if r < .6 else 0)
            top = int(round(top))
            for y in range(top, base + 1):
                lit = x < x0 + w / 2
                c = ramp('qc_icepalace_city', 2.2 + (.6 if lit else 0) + .4 * (y - top) / 6)
                if y == top:
                    c = ramp('qc_snow', 3.6 if lit else 2.6)
                put(im, x, y, c)
            tops[x] = min(tops.get(x, 99), top)
    # windows: single warm dots, never two side by side
    used = set()
    for x0, w, h, r in houses:
        for j in range(2):
            x = x0 + 1 + int(rnd.random() * max(1, w - 2))
            y = base - 1 - int(rnd.random() * max(1, h - 3))
            if 0 <= x < N and y > tops.get(x, 0) + 1 and not any(abs(x - u) < 5 and abs(y - v) < 3 for u, v in used):
                if rnd.random() < .7:
                    put(im, x, y, ramp('qc_window', 7.4 + 2 * rnd.random()))
                    used.add((x, y))
    for x, y in ((61, 31), (59, 36), (2, 33), (17, 33), (47, 32)) if art else ((49, 33), (53, 37), (12, 34), (16, 37)):
        if not any(abs(x - u) < 4 and abs(y - v) < 3 for u, v in used) and y > tops.get(x, 0) + 1:
            put(im, x, y, ramp('qc_window', 8.6))
            used.add((x, y))


# ---- the palace

COURSE = 4
GEOM = {
    True: dict(foot=48, gate=(29, 35, 42), lamps_x=(11, 22, 42, 53),
               # x0, x1, top row, tone, merlon (first column, width, gap), shaded side columns
               masses=[(6, 14, 23, 4.4, (6, 2, 1), 2), (50, 58, 23, 4.4, (50, 2, 1), 2),
                       (6, 58, 35, 4.0, (6, 2, 2), 0),
                       (19, 45, 27, 4.8, (19, 2, 2), 3),
                       (27, 37, 9, 5.0, (27, 2, 2), 3)],
               slits=((32, 14, 18), (10, 28, 31), (54, 28, 31))),
    False: dict(foot=50, gate=(29, 35, 44), lamps_x=(12, 23, 41, 52),
                masses=[(0, 8, 20, 4.4, (0, 2, 1), 2),
                        (0, 63, 38, 4.0, (1, 2, 2), 0),
                        (19, 45, 31, 4.8, (19, 2, 2), 3),
                        (55, 63, 9, 5.0, (55, 2, 1), 2)],
                slits=((59, 14, 18), (4, 25, 28))),
}


def course_of(y, art):
    return max(0, (GEOM[art]['foot'] - y) // COURSE)


def joints(seed, course, x0, x1):
    """The columns of a course's upright joints: uneven blocks of 5-8."""
    out, x = [], x0 + 2 + round(4 * noise(seed, course, 3))
    while x < x1 - 2:
        out.append(x)
        x += 5 + round(3 * noise(x, course, seed + 5))
    return out


def mass(T, box, seed, foot):
    x0, x1, top, tone, (mx, mw, gap), side = box
    below = None
    for y in range(foot, top - 1, -1):
        c = (foot - y) // COURSE
        row = (foot - y) % COURSE                             # 0 the lowest row of a course, 3 its joint
        if row == 0 or below is None:
            ends = joints(seed, c, x0, x1 - side)
            if below is not None:                             # no joint right over one below
                ends = [e for e in ends if all(abs(e - b) > 1 for b in below)]
            cur = ends
        if row == COURSE - 1:
            below = cur
        lamps = [x0 + 1 + (x1 - side - x0 - 2) * noise(c, seed, 12 + j) for j in range(2)]
        for x in range(x0, x1 + 1):
            which = sum(e < x for e in cur)
            own = noise(which, c, seed + 9) - .5
            left = max([x0 - 1] + [e for e in cur if e < x])
            right = min([x1 - side + 1] + [e for e in cur if e > x])
            s = tone + 1.6 * own
            s += 2.4 * max(math.exp(-((x - lx) / 3.2) ** 2) for lx in lamps) * (.6 + .8 * noise(which, c, seed + 3))
            s += .9 if row == 2 else -.6 if row == 0 else 0  # the top of each block catches the light
            s += .6 if x == left + 1 else -.5 if x == right - 1 else 0
            if row == COURSE - 1:
                s = 7.2 + .5 * own                            # the packed-snow joint between courses
            elif x in cur:
                s = 6.6 + .4 * own
            if x > x1 - side:                                 # the shaded side of a tower, in depth
                s = tone - 1.6 + own + (1.6 if row == COURSE - 1 else 0) - (.6 if x == x1 else 0)
            if y == top:
                s = 8.6 if x <= x1 - side else 6.0
            if x == x0 and y > top:
                s = max(s, 7.4)
            T[(x, y)] = min(s, 9.6)
    x = mx
    while x + mw - 1 <= x1:
        for i in range(mw):
            sh = x + i > x1 - side
            for j, s in ((1, 6.6), (2, 7.0), (3, 9.0)):
                T[(x + i, top - j)] = s - (2.4 if sh else .8 * i)
        x += mw + gap


def palace(art):
    """{(x, y): step of light} for the palace, its gateway left out; and the gateway's opening."""
    g = GEOM[art]
    T = {}
    for i, box in enumerate(g['masses']):
        mass(T, box, 20 + 7 * i, g['foot'])
    for x, a, b in g['slits']:                                # one slim lit window to a tower, never a pair
        for y in range(a, b + 1):
            T[(x, y)] = 9.6 if y > a else 8.0
            for nx in (x - 1, x + 1):                         # its light glows into the ice beside it
                if (nx, y) in T:
                    T[(nx, y)] = max(T[(nx, y)], 6.4)
    a0, a1, spring = g['gate']
    r = (a1 - a0 + 1) / 2
    mid = (a0 + a1 + 1) / 2
    hole = set()
    for y in range(spring - 6, g['foot'] + 1):
        for x in range(a0 - 2, a1 + 3):
            d = math.hypot(x + .5 - mid, min(0, y + .5 - spring))
            if d <= r:
                T.pop((x, y), None)
                hole.add((x, y))
            elif d <= r + 1.3:                               # the ring of wedge-shaped blocks round it
                T[(x, y)] = 8.8 if x + .5 < mid + 1 else 7.0
    return T, hole


_PAL = {}


def palace_maps(art):
    if art not in _PAL:
        _PAL[art] = palace(art)
    return _PAL[art]


def gateway(im, art, hole):
    """Through the gateway: the blue of the court beyond and warm light on its snow."""
    foot = GEOM[art]['foot']
    ys = [y for _, y in hole]
    top = min(ys)
    for x, y in hole:
        t = (y - top) / max(1, foot - top)
        c = mix('#141A5A', '#2E2A72', t)
        if t > .7:
            c = mix(c, ramp('qc_snow', 4.4), (t - .7) / .3 * .7)
        put(im, x, y, c)


# ---- the snowy plain, the path, the lamps

def path_y(x, art):
    """The middle row of the skating path at column x: nearer the viewer in the middle; the same at both edges."""
    y0 = 54.0 if art else 55.5
    return y0 + 1.6 * math.cos(2 * math.pi * (x + .5 - 32) / 64)


HALF = 2.6        # half the path's width, in rows


def lamp_spots(art):
    g = GEOM[art]
    return [(x, int(round(path_y(x, art) - HALF)) - 1) for x in g['lamps_x']]


def lamplight(x, y, art):
    t = 0.0
    for lx, foot in lamp_spots(art):
        hy = foot - 6
        t += math.exp(-((x - lx) / 4.5) ** 2 - ((y - hy - 3) / 5.0) ** 2)
    return min(1.0, t)


def plain(im, art):
    """The snow from the city's foot to the front: pale with the sky's rose far off, lilac and blue nearer, warm under
    the lamps."""
    base = 39 if art else 41
    for y in range(base + 1, N):
        for x in range(N):
            t = (y - base) / (N - base)
            n = vnoise(x * .7, y * 1.3, 5.0, 31)
            step = 5.2 - 2.8 * t + 1.2 * (n - .5) + 3.2 * lamplight(x, y, art)
            put(im, x, y, ramp('qc_snow', step))


def palace_glow(im, art, p):
    """The palace's light on the snow at its foot and on the sky round it, in the colour of its lowest course."""
    foot = GEOM[art]['foot']
    c = ice(stage(p, 0), 6)
    for y in range(foot + 1, min(N, foot + 7)):
        for x in range(N):
            if y >= path_y(x, art) - HALF - 1:
                continue
            a = .32 * (1 - (y - foot - 1) / 6) * (1 - lamplight(x, y, art))
            put(im, x, y, c, a)


def halo(im, art):
    """A still blue glow in the air round the palace."""
    T, _ = palace_maps(art)
    for y in range(N):
        for x in range(N):
            if (x, y) in T:
                continue
            d = min((abs(x - qx) + abs(y - qy) for qx, qy in ((x + dx, y + dy) for dx in range(-3, 4)
                                                                for dy in range(-3, 4)) if (qx, qy) in T), default=9)
            if d < 4:
                a = .22 * (1 - d / 4)
                if not art and 10 <= x <= 54 and y <= 27:
                    a = 0
                put(im, x, y, '#5C7CE0', a)


def rink(im, art):
    """The frozen path: pale ice with the palace's blue in it, a lip of snow along each edge, and the lamps' light
    lying on it in flat level bars."""
    for x in range(N):
        m = path_y(x, art)
        for y in range(int(m - HALF - 1), int(m + HALF + 2)):
            v = y + .5 - m
            if abs(v) <= HALF:
                t = (v + HALF) / (2 * HALF)
                c = ramp('qc_icepalace_rink', 3.6 - 1.6 * t + .6 * vnoise(x * .4, y * 2, 4, 3))
                put(im, x, y, c)
            elif -HALF - 1 < v < -HALF:
                put(im, x, y, ramp('qc_snow', 7.6 + 2 * lamplight(x, y, art)))
            elif HALF < v < HALF + 1:
                put(im, x, y, ramp('qc_snow', 3.0 + 2 * lamplight(x, y, art)))
    for lx, foot in lamp_spots(art):
        for y in range(foot + 1, foot + 6):
            for x in range(lx - 3, lx + 4):
                if abs(y + .5 - path_y(x, art)) > HALF:
                    continue
                a = .55 * math.exp(-((x - lx) / 1.8) ** 2 - ((y - foot - 2) / 1.6) ** 2)
                if x == lx:
                    a = max(a, .8 - .14 * (y - foot - 1))
                put(im, x, y, '#FFB860', a)


def lamps(im, art):
    """A dark post and a lantern three wide by two, warm, under a dark cap."""
    post = '#1C1846'
    for lx, foot in lamp_spots(art):
        hy = foot - 6
        for y in range(hy + 2, foot + 1):
            put(im, lx, y, post)
        for i in range(3):
            put(im, lx - 1 + i, hy - 1, post)
        for i, c in enumerate(('#FFB860', '#FFF4CC', '#FFB860')):
            put(im, lx - 1 + i, hy, c)
        for i, c in enumerate(('#E8844C', '#FFD27A', '#E8844C')):
            put(im, lx - 1 + i, hy + 1, c)


def lamp_halos(im, art):
    for lx, foot in lamp_spots(art):
        hy = foot - 6
        cx, cy = lx + .5, hy + 1.0
        for y in range(hy - 7, hy + 9):
            for x in range(lx - 7, lx + 8):
                if not (0 <= x < N and 0 <= y < N):
                    continue
                d = math.hypot(x + .5 - cx, (y + .5 - cy) * 1.1) / 6.5
                if d < 1 and not (lx - 1 <= x <= lx + 1 and hy - 1 <= y <= hy + 1) and not (x == lx and y > hy):
                    put(im, x, y, mix('#D86A60', '#FFC878', 1 - d), .4 * (1 - d) ** 2)


# ---- the snow sculptures

SNOW = {'L': 8.6, 'l': 7.4, 'M': 6.0, 'm': 4.8, 'S': 3.8, 'D': 2.8}
WAVE = ['.......LLLL..',
        '.....LLlllLL.',
        '....LlMMmmlLL',
        '...LlMmSSDDlm',
        '..LlMmSD...Dm',
        '..lMmSD......',
        '.LlMmSD......',
        '.lMMmSSD.....',
        'LlMMmmSSDD...',
        'mmmmmmmSSSSD.']
STACK = ['..LLLL.',
         '..LlMm.',
         '..lMmS.',
         'LLLLLLm',
         'LlMLlMS',
         'lMmlMmS',
         'mmSmmSD']


def arch_rows(w=13, h=7):
    """A broad snow arch, carved round: a thick ring over two legs, lit from the left, its inner face in shade."""
    cx, cy = w / 2, 4.6
    ro, ri = w / 2, 2.6
    rows = []
    for y in range(h):
        row = ''
        for x in range(w):
            px, py = x + .5 - cx, y + .5 - cy
            d = math.hypot(px, min(0., py))
            inner = abs(px) < ri and (py > 0 or d < ri)
            if d > ro or inner:
                row += '.'
                continue
            depth = ro - d if py <= 0 else min(ro - abs(px), abs(px) - ri)
            under = (py > -1 and abs(px) < ri + 1.2) or (py <= 0 and d < ri + 1.2)
            if under:
                ch = 'S' if px < 0 else 'D'
            elif px < -1:
                ch = 'L' if depth < 1.2 else 'l'
            elif px < 1.5:
                ch = 'l' if py < -3 else 'M'
            else:
                ch = 'M' if depth > 1.2 else 'm'
            row += ch
        rows.append(row)
    return rows


ARCH = arch_rows()


def sculptures(im, art, near):
    spots = ((0, 40, WAVE), (57, 41, STACK), (45, 57, ARCH)) if art else ((0, 41, WAVE), (57, 43, STACK), (45, 57, ARCH))
    for x0, y0, rows in spots:
        if (rows is ARCH) != near:
            continue
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in SNOW:
                    x, y = x0 + i, y0 + j
                    w = lamplight(x, y, art)
                    put(im, x, y, ramp('qc_snow', SNOW[ch] + 1.6 * w))
        foot = y0 + len(rows)
        for i in range(-1, len(rows[-1]) + 1):
            put(im, x0 + i, foot, ramp('qc_snow', 2.4), .5)


# ---- the skaters

SKATERS = [  # toque, coat, skin, direction, lane (rows from the middle), start x, beat phase, twirls
    ('#FFD23C', '#2AA8B8', '#F0BC94', 1, -1.0, 20, 0, False),
    ('#46E0CC', '#D8386A', '#A87048', -1, 1.2, 40, 1, False),
    ('#A86CF0', '#FFC23C', '#E8B08C', 1, .2, 9.7, 2, True),
    ('#5AA0FF', '#F07A3C', '#C8946C', -1, -.6, 58, 1, False),
]
HAIR = '#2A1830'
LEGS = '#1E1E4A'

GLIDE = [['.TT', '.hs', '.CC', '.Ca', 'll.'],      # pushing off: legs back
         ['.TT', '.hs', '.CC', '.aC', '.ll']]      # gliding: legs under
SPIN = [['.TT', '.hs', '.CC', '.CC', '.ll'],      # facing right
        ['.TT', '.ss', '.CC', '.CC', '.ll'],      # facing us
        ['.TT', '.sh', '.CC', '.CC', '.ll'],      # facing left
        ['.TT', '.hh', '.CC', '.CC', '.ll']]      # facing away


KEYS = FRAMES // 3          # a skater takes a new place once a beat: 16 places a loop


def skater_place(i, q):
    """Where skater i is at its place q (0..15), its pose and the way it faces."""
    tq, coat, skin, d, lane, x0, ph, twirl = SKATERS[i]
    q %= KEYS
    if not twirl:
        return (x0 + d * 4 * q) % 64, GLIDE[q % 2], d
    # the twirler glides in, stops in front of the gateway for four places and turns once round, then glides on
    stop0, stop1 = 4, 8
    v = 64 / (KEYS - (stop1 - stop0))
    run = q if q < stop0 else stop0 if q < stop1 else q - (stop1 - stop0)
    x = (x0 + v * run) % 64
    if stop0 <= q < stop1:
        return x, SPIN[q - stop0], 1
    return x, GLIDE[q % 2], d


def draw_skater(im, i, q, art):
    tq, coat, skin, d, lane, x0, ph, twirl = SKATERS[i]
    x, rows, facing = skater_place(i, q)
    legend = {'T': tq, 'h': HAIR, 's': skin, 'C': coat, 'a': mix(coat, '#101030', .3), 'l': LEGS}
    for rep in (0, -64, 64):
        xx = int(round(x)) + rep
        feet = int(round(path_y(xx + 1, art) + lane))
        for j, row in enumerate(rows):
            r = row if facing > 0 else row[::-1]
            for u, ch in enumerate(r):
                if ch in legend:
                    c = legend[ch]
                    w = lamplight(xx + u, feet - 4 + j, art)
                    c = mix(mix(c, '#283070', .15), mix(c, '#FFE8B8', .3), min(1., .4 + .6 * w))
                    put(im, xx + u, feet - 4 + j, c)


def skaters(im, k, art):
    """Each skater on its own phase of the beat: a place held for two frames, then a frame half-way to the next, so
    that no pixel a skater passes goes light, dark and light again in under 0.6 s."""
    order = sorted(range(len(SKATERS)), key=lambda i: SKATERS[i][4])
    for i in order:
        m = (k + SKATERS[i][6]) % FRAMES
        q, r = divmod(m, 3)
        if r:
            draw_skater(im, i, q, art)
        else:
            a, b = im.copy(), im.copy()
            draw_skater(a, i, q - 1, art)
            draw_skater(b, i, q, art)
            im[:] = (a + b) / 2


# ---- snowflakes

def flakes(depth):
    rnd = random.Random(40 + depth)
    period, count = ((32, 7), (64, 4))[depth]
    return [((i + .8 * rnd.random()) * N / count, rnd.random(), rnd.uniform(.8, 2.0), rnd.random(), period)
            for i in range(count)]


FLAKES = [flakes(0), flakes(1)]


def still_fade(x, y, art):
    if art:
        return 1.0
    side = max(0, 9 - x, x - 55)
    return min(1.0, max(side / 4, (y - 27) / 4 if y > 27 else 0))


def snow(im, b, depth, art):
    for x0, ph, sway, sp, period in FLAKES[depth]:
        y = (ph + b / POSES) * period - period
        while y < N + 2:
            x = x0 + sway * math.sin(2 * math.pi * (y / 40 + sp))
            rows = ['o'] if depth == 0 else (['oo', 'o.'] if int(x0) % 2 else ['o', 'o'])
            for q, (_, a) in pk.part_cover(rows, {'o': '#FFFFFF'}, x % N, y).items():
                c = mix('#A8B0E8' if depth == 0 else '#DCE0FA', '#FFE2B0', lamplight(*q, art))
                put(im, *q, c, a * (.5 if depth == 0 else .8) * still_fade(*q, art))
            y += period


# ---- a frame

_BACK, _FRONT = {}, {}


def back(art):
    if art not in _BACK:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(sky_colour(art, y))
        clouds(im, art)
        city(im, art)
        plain(im, art)
        halo(im, art)
        _BACK[art] = im
    return _BACK[art].copy()


def frame(k, art):
    b = beat(k)
    im = back(art)
    snow(im, b, 0, art)
    palace_glow(im, art, b)
    T, hole = palace_maps(art)
    for (x, y), s in T.items():
        put(im, x, y, ice(stage(b, course_of(y, art)), s))
    gateway(im, art, hole)
    sculptures(im, art, False)
    rink(im, art)
    sculptures(im, art, True)
    lamp_halos(im, art)
    lamps(im, art)
    skaters(im, k, art)
    snow(im, b, 1, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'icewave')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'blue hour': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
