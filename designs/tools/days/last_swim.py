"""last-swim: Last Swim of Summer, Days to Mark (6 September 2027, Labor Day).

A lake at golden hour on the last evening of summer. The low sun sits just over the far shore and lays a path of
gold across the water. A plain wooden dock runs out from the near bank on evenly spaced posts, with a ladder at its
end; two friends sit on the boards with their feet over the edge, one towel hangs over the side and another lies
folded on the boards. A green canoe is pulled up on the sand in front. The maple on the bank has its first red
leaves, and one of them floats on the lake. The art version adds long gold-lit clouds and beach grass on the
near sand. No words.

The loop (48 frames at 200 ms, 9.6 s) is one last swim. A girl in a coral swimsuit stands on the boards, crouches,
runs to the end and jumps, tucks into a cannonball and drops. The water rises in one crown and falls back, its rings
spread and fade, rocking the leaf, and the friends cheer. She comes up smiling, swims to the ladder, climbs out, sits a moment on the
end of the deck and walks back to where she started, so the loop joins where it began.

Everyone is small and on one scale with the dock and the canoe: she is 13 px high, the canoe 40 px long. The
ladder hangs below the boards' line and the sun's path leaves it alone, so no rail crosses a level line. Every pose
lasts two frames (everything changes on even frames only). The crown grows over two poses, hangs for two and sinks
over three, in cream and gold tones rather than white, so it never flashes.

Frames are composed whole, fitted to one palette and calmed, then pressed into a still scene and one moving layer.
The checks, calm(), settle(), press() and the review views are copied from juneteenth.py (this series has no kit).
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'landscape'))
from night_kit import rgb, mix, contrast, fit_palette  # noqa: E402
from landkit import DESIGNS  # noqa: E402
from lib import render_frames  # noqa: E402
import paint_kit  # noqa: E402
from paint_kit import N, C, near_calm, finish  # noqa: E402

SLUG = 'last-swim'
FRAMES = 48
SPEED = 200
META = {"title": "Last Swim of Summer", "category": "holiday",
        "description": "One last cannonball off the dock at golden hour, friends cheering on the boards and the canoe "
                       "pulled up for the season. #laborday #lastswim #pixelart"}

# Clock in deep navy, date in deep plum, on the light evening sky.
TEXT = ('#0A1840', '#5C0A38')
MIN_TEXT_CONTRAST = 4.5

# The comfort rule: no pixel brightens and dims faster than this; no pixel goes on, off and on
# again (each change >= FLICKER_DELTA luma) in under FLICKER_SECONDS; no more than FLASH_SHARE
# of the panel jumps 20 L* in one step.
MAX_HZ = 2.0
FLICKER_DELTA = 12
FLICKER_SECONDS = 0.5
FLASH_SHARE = 0.05

INK = '#2A1A2E'

# where things are in each version: the horizon's row and the deck's top row
LAY = {False: {'H': 31, 'D': 46}, True: {'H': 24, 'D': 39}}


def luma(c):
    r, g, b = rgb(c)
    return 0.299 * r + 0.587 * g + 0.114 * b


def put(f, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        f[(x, y)] = c


def stamp(rows, pal, x0, y0, flip=False):
    """{(x, y): colour} of rows of letters with their top left at (x0, y0)."""
    out = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch not in '. ':
                out[(x0 + i, y0 + j)] = pal[ch]
    return out


def line(points, c):
    """A one-pixel line through points."""
    out = {}
    for a, b in zip(points, points[1:]):
        n = max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1)
        for i in range(n + 1):
            out[(round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n))] = c
    return out


def lay(f, fig, edge=INK):
    """The figure on the picture with a dark edge round it."""
    if edge:
        for x, y in fig:
            for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if p not in fig:
                    put(f, *p, edge)
    for (x, y), c in fig.items():
        put(f, x, y, c)


def moved(fig, dx, dy):
    return {(x + dx, y + dy): c for (x, y), c in fig.items()}


# ---- the sky, the sun and the far shore

def sky(y, art):
    H = LAY[art]['H']
    stops = [(H - 31, '#7A9ECC'), (H - 22, '#9CA6CC'), (H - 13, '#D2ACA8'), (H - 6, '#F0AC7E'), (H, '#F69C62')]
    if y <= stops[0][0]:
        return stops[0][1]
    for (a, p), (b, q) in zip(stops, stops[1:]):
        if y <= b:
            return mix(p, q, round((y - a) / (b - a) * 6) / 6)
    return stops[-1][1]


SUN = {False: (36, 27, 4.2), True: (36, 19, 4.6)}


def far_top(x, art):
    """The far shore's top row at column x: low wooded hills, dipping where the sun sets."""
    H = LAY[art]['H']
    sx = SUN[art][0]
    hill = 2.2 + 1.6 * math.sin((x + 5) / 9.0) + 0.9 * math.sin(x / 4.3)
    tip = 1 if (x * 7 + 3) % 5 == 0 else 0
    dip = max(0.0, 1 - abs(x - sx) / 9.0) * 2.4
    return int(round(H - max(1.0, hill + tip - dip)))


HAZE = ('#C99AA4', '#B88C9E')
SHORE = ('#6C5478', '#5A4670', '#D08A80')


def backdrop(art):
    H = LAY[art]['H']
    f = {(x, y): sky(y, art) for y in range(N) for x in range(N)}
    sx, sy, r = SUN[art]
    for y in range(N):
        for x in range(N):
            d = math.hypot(x - sx, (y - sy) * 1.05)
            if d < r + 7 and y <= H:
                f[(x, y)] = mix(f[(x, y)], '#FFE7AE', round(0.5 * (1 - (d - r) / 7) ** 1.6 * 8) / 8 if d > r else 0)
            if d <= r:
                f[(x, y)] = '#FFF3CE' if d < r - 1.3 else '#FFE19C'
    for x in range(N):                                   # the hazy hills beyond, then the wooded shore
        far = int(round(H - 4.5 - 1.6 * math.sin(x / 13.0 + 1.2)))
        for y in range(far, H + 1):
            f[(x, y)] = HAZE[y > far + 1]
        top = far_top(x, art)
        for y in range(top, H + 1):
            near_sun = abs(x - sx) < 11
            f[(x, y)] = SHORE[2] if (y == top and near_sun) else SHORE[0] if y < H - 1 else SHORE[1]
    return f


# ---- the water

def water_base(y, art):
    H = LAY[art]['H']
    stops = [(H + 1, '#D8987E'), (H + 3, '#B07E92'), (H + 8, '#7C6C9A'), (H + 17, '#52528A'), (63, '#3E4074')]
    for (a, p), (b, q) in zip(stops, stops[1:]):
        if y <= b:
            return mix(p, q, round((y - a) / max(1, b - a) * 6) / 6)
    return stops[-1][1]


def wave_cell(x, y, art):
    """Light and dark wavelets: long dashes, longer near the viewer. 1 light, -1 dark, 0 none."""
    H = LAY[art]['H']
    d = y - H
    long = 2 + d // 5
    i = (x + (y * 5) % 11) // long
    h = (i * 37 + y * 11) % 9
    return 1 if h == 0 else -1 if h in (4,) else 0


def path_half(y, art):
    H = LAY[art]['H']
    return 2.0 + 0.36 * (y - H)


def water(f, k, art):
    """The lake: its colour by depth, the shore's mirror, wavelets, and the sun's path, which shimmers slowly."""
    H = LAY[art]['H']
    sx = SUN[art][0]
    for y in range(H + 1, N):
        base = water_base(y, art)
        shift = round(1.1 * math.sin(2 * math.pi * k / FRAMES + y * 0.9))
        for x in range(N):
            c = base
            top = far_top(x, art)
            if y - H <= min(4, H - top + 1) and abs(x - sx) > 6:            # the far shore's mirror
                c = mix(c, SHORE[1], 0.55 if (y - H) % 2 else 0.4)
            w = wave_cell(x, y, art)
            if w == 1:
                c = mix(c, '#FFE2B8', 0.22)
            elif w == -1:
                c = mix(c, '#2C2C5E', 0.18)
            behind_ladder = LADDER[0] - 1 <= x <= LADDER[1] + 1 and LAY[art]['D'] < y <= LAY[art]['D'] + 7
            if (y - H) % 2 == 1 and not behind_ladder:   # the sun's path: level lines of light, every other row
                half = path_half(y, art)
                r = (y * 37) % 7 / 6
                wide = half * (0.55 + 0.45 * r) + (0.5 if shift > 0 else 0)
                u = abs(x - sx - (0.5 if shift < 0 else 0)) / max(wide, 0.6)
                if u <= 1:
                    c = mix(c, '#FFE29E' if u < 0.45 else '#FCC47E', 0.9 if u < 0.7 else 0.55)
            f[(x, y)] = c


# ---- the near bank, the maple, the canoe

def bank_edge(y, art):
    D = LAY[art]['D']
    return 6 + 44 * (y - D - 2) / (N - 3 - D)


SAND = ('#D8A672', '#C09060', '#A07252', '#86604C')
GRASS = ('#58703A', '#7A8C40', '#A2A450')


def bank(f, art):
    D = LAY[art]['D']
    for y in range(D + 2, N):
        xe = bank_edge(y, art)
        for x in range(N):
            if x > xe:
                if x <= xe + 1.2:
                    f[(x, y)] = mix(f[(x, y)], '#FFE4B4', 0.45)      # the lap of water on the sand
                continue
            edge = xe - x
            c = SAND[3] if edge < 1.0 else SAND[2] if edge < 2.2 else SAND[1] if (x * 3 + y * 5) % 13 < 2 else SAND[0]
            if y < D + 7 and x < xe - 3 - (y - D) * 0.5:
                c = GRASS[1] if (x + y) % 3 else GRASS[0]
                if (x * 5 + y) % 7 == 0:
                    c = GRASS[2]
            f[(x, y)] = c


MAPLE_LEAF = ('#3C5836', '#557040', '#748A48', '#D0582E', '#F0903A', '#B83A2C')


def maple(f, art):
    """A maple on the bank at the left edge, its first leaves turned."""
    trunk_top = 4 if art else 12
    D = LAY[art]['D']
    for y in range(trunk_top, D + 1):
        for x in range(0, 3):
            put(f, x, y, '#4E3A44' if x < 2 else '#7A5A54')
    # (x, y, radius, turned): a turned clump is red and orange instead of green
    clumps = ([(2, 3, 6, 0), (9, 1, 5, 0), (16, -1, 5, 1), (4, 11, 5, 0), (11, 7, 4, 1), (23, -2, 4, 0)] if art else
              [(1, 9, 5, 0), (6, 6, 4, 1), (2, 15, 4, 0), (8, 1, 4, 0), (1, 1, 5, 0)])
    green, turned = MAPLE_LEAF[:3], (MAPLE_LEAF[5], MAPLE_LEAF[3], MAPLE_LEAF[4])
    for cx, cy, r, red in clumps:
        for y in range(cy - r - 1, cy + r + 2):
            for x in range(cx - r - 1, cx + r + 2):
                d = math.hypot(x - cx, (y - cy) * 1.1)
                if d <= r + 0.4 * math.sin(math.atan2(y - cy, x - cx) * 5 + cx) and 0 <= x < N and 0 <= y < N:
                    if not art and x > 9:
                        continue
                    s = ((x - cx) * 0.7 - (y - cy) * 0.7) / r        # lit from the low sun on the right
                    t = 2 if s > 0.35 else 1 if s > -0.3 else 0
                    f[(x, y)] = (turned if red else green)[t]


CANOE = {'g': '#F4D8A0', 'w': '#6A4038', 'v': '#479478', 'h': '#33806C', 'H': '#24604F'}


def canoe(f, art):
    """A green canoe pulled up on the sand, its bow at the water's edge: a long low hull whose gunwale sweeps up to
    both ends, seen a little from above, so a dark strip of its inside shows over the near gunwale."""
    D = LAY[art]['D']
    keel = D + 14
    x0, x1 = 2, 41
    hull = {}
    for x in range(x0, x1 + 1):
        u = (x - x0) / (x1 - x0)
        e = abs(2 * u - 1)
        top = keel - 2 - round(4.0 * e ** 4.5)
        bottom = keel - round(3.8 * e ** 3.6)
        inside = e < 0.82
        for y in range(top - (1 if inside else 0), bottom + 1):
            j = y - top
            if j == -1:
                c = CANOE['w']
            elif j == 0:
                c = CANOE['g']
            else:
                c = CANOE['H'] if y == bottom and e < 0.9 else CANOE['v'] if j == 1 and 0.2 < u < 0.8 else CANOE['h']
            hull[(x, y)] = c
    for x in range(x0 + 4, x1 - 3):                      # its shadow on the sand
        put(f, x, keel + 2, SAND[2])
    lay(f, hull)


# ---- the dock

POSTS = (1, 8, 15, 22, 29, 36, 43)
DECK_END = 44
WOOD = ('#F2C482', '#C48656', '#7C5242', '#6A4636', '#A26E4A')
RAIL = ('#E6E2EA', '#9A98AE')
LADDER = (38, 43)


def dock(f, art):
    D = LAY[art]['D']
    W = D + 5
    for x in range(0, DECK_END + 1):
        put(f, x, D, WOOD[0])
        put(f, x, D + 1, WOOD[1])
        put(f, x, D + 2, WOOD[2])
    for px in POSTS:
        for y in range(D + 3, W):
            put(f, px, y, WOOD[3])
            put(f, px + 1, y, WOOD[4])
        for y in range(W, W + 4):                        # their mirror, as wide as they are, fading down
            for q in (px, px + 1):
                if f.get((q, y)) and bank_edge(y, art) < q:
                    put(f, q, y, mix(f[(q, y)], '#2E2850', 0.5 - 0.1 * (y - W)))
    for x in range(0, DECK_END + 1):                     # the deck's dark mirror
        if bank_edge(W, art) < x:
            put(f, x, W, mix(f[(x, W)], '#2E2850', 0.35))
    # the ladder hangs from under the deck's edge: two pale rails, with rungs only between them, so that nothing
    # crosses the boards' line
    a, b = LADDER
    for x in (a, b):
        for y in range(D + 1, W + 2):
            put(f, x, y, RAIL[0] if y < W else mix(RAIL[0], f[(x, y)], 0.45))
    for y in (D + 3, W + 1):
        for x in range(a + 1, b):
            put(f, x, y, RAIL[1] if y < W else mix(RAIL[1], f[(x, y)], 0.5))


TOWEL = {'t': '#38A2B4', 'T': '#6CCAD2', 'y': '#FFD55C', 'p': '#F2849A', 'P': '#FFB0BC', 'q': '#C85C78'}


def towels(f, art):
    D = LAY[art]['D']
    f.update(stamp(['TTTT', 'tttt', 'yyyy', 'tttt', 'yyyy', 'y.y.'], TOWEL, 17, D))
    f.update(stamp(['PPPPq', 'ppppq'], TOWEL, 23, D - 2))


# ---- the people

PEOPLE = {
    'swimmer': {'f': '#98623E', 'F': '#C08A5E', 'd': '#6E4430', 'h': '#2C1A22', 'H': '#6A4650',
                'c': '#F25A4A', 'C': '#FF8E6C', 'k': '#B43C40'},
    'older': {'f': '#EEC6A0', 'F': '#FFE0C2', 'd': '#C89A7A', 'h': '#C2BECE', 'H': '#F0EEF6',
              'c': '#4C8ECC', 'C': '#80BAE8', 'k': '#34689C'},
    'kid': {'f': '#BC8256', 'F': '#E0A878', 'd': '#94603F', 'h': '#3A2420', 'H': '#7C5444',
            'c': '#FFC23C', 'C': '#FFE07C', 'k': '#D8922C'},
}
HEAD = ['.hhH.',
        'hhhhH',
        'hefeF',
        'dfffF',
        '.fmmF',
        '..ff.']


def tones(who):
    t = dict(PEOPLE[who])
    t['e'] = '#1C1018'
    t['m'] = mix(t['d'], '#B0303C', 0.45)
    return t


def head(who, flip=False, rows=HEAD):
    """A 5 x 6 head with its top left at (0, 0), facing right (flip: left)."""
    t = tones(who)
    out = stamp(rows, t, 0, 0, flip)
    if flip:                                             # the low sun stays on the right
        for (x, y), c in list(out.items()):
            if c == t['F'] and x == 0:
                out[(x, y)] = t['f']
    return out


def body(who, arms, legs, lean=0, rise=0, flip=False):
    """A standing figure, its feet's row at 0 and its middle at column 0: head, a swimsuit, and one-pixel arms
    and legs along the given joints (far limb first, as seen facing right)."""
    t = tones(who)
    s = -1 if flip else 1
    out = {}
    for limb, tone_ in ((legs[0], 'd'), (arms[0], 'd')):
        out.update(line([(s * x, y - rise) for x, y in limb], t[tone_]))
    for y in range(-6, -2):
        for x in (-1, 0, 1):
            out[(x, y - rise)] = t['C'] if s * x > 0 else t['k'] if s * x < 0 and y < -3 else t['c']
    for limb, tone_ in ((legs[1], 'F'), (arms[1], 'F')):
        out.update(line([(s * x, y - rise) for x, y in limb], t[tone_]))
    out.update(moved(head(who, flip), -2 + s * lean, -12 - rise))
    return out


POSES = {
    'stand': ([(-2, -6), (-2, -4)], [(2, -6), (2, -4)]),
    'ready': ([(-2, -6), (-3, -4)], [(2, -6), (1, -4)]),
    'runA': ([(-2, -6), (-1, -4), (0, -4)], [(2, -6), (1, -4), (-1, -3)]),
    'runB': ([(-2, -6), (-3, -4), (-4, -5)], [(2, -6), (3, -5), (4, -6)]),
    'leap': ([(-2, -6), (-3, -8), (-4, -10)], [(2, -6), (3, -8), (4, -10)]),
    'walkA': ([(-2, -6), (-3, -4)], [(2, -6), (2, -4)]),
    'walkB': ([(-2, -6), (-2, -4)], [(2, -6), (3, -4)]),
}
LEGS = {
    'stand': ([(-1, -2), (-1, 0)], [(1, -2), (1, 0)]),
    'ready': ([(-1, -2), (-2, -1), (-1, 0)], [(1, -2), (2, -1), (1, 0)]),
    'runA': ([(-1, -2), (-3, 0)], [(1, -2), (3, -1), (3, 0)]),
    'runB': ([(-1, -2), (1, -1), (2, -2)], [(1, -2), (-1, -1), (-3, -1)]),
    'leap': ([(-1, -2), (-3, -1), (-4, -2)], [(1, -2), (0, 0), (-2, 0)]),
    'walkA': ([(-1, -2), (-2, 0)], [(1, -2), (2, 0)]),
    'walkB': ([(-1, -2), (-1, 0)], [(1, -2), (1, 0)]),
}


def figure(who, pose, flip=False, rise=0):
    arms, legs = POSES[pose], LEGS[pose]
    lean = 1 if pose in ('ready', 'runA', 'runB', 'leap') else 0
    down = 1 if pose == 'ready' else 0
    fig = body(who, arms, legs, lean, rise, flip)
    if down:
        fig = {(x, y + (1 if y < -2 else 0)): c for (x, y), c in fig.items()}
    return fig


TUCK = ['..hhhH..',
        '.chhhhH.',
        'cchefeFf',
        'ccdffmFF',
        'kcCffffF',
        '.kcCdddF',
        '..kkk...']


def tuck(who='swimmer'):
    """The cannonball: knees up to the chin, arms round the shins; its middle at (0, 0)."""
    return stamp(TUCK, tones(who), -4, -4)


def swimmer_in_water(who, x, y, stroke):
    """Her head and shoulders above the water line y; one arm reaching forward when `stroke`."""
    t = tones(who)
    out = moved(head(who, flip=True), x - 2, y - 6)
    for dx in (-1, 0, 1):
        out[(x + dx, y)] = t['c'] if dx else t['k']
    if stroke:
        out.update(line([(x - 2, y), (x - 4, y - 1), (x - 5, y - 1)], t['F']))
    return out


def climber(who, x, W, D):
    """At the ladder, facing it: head and shoulders out of the water, a hand on the deck's edge each side.
    Returns the figure without what is under the water."""
    t = tones(who)
    out = {}
    top = W - 8
    for s_, c in ((-1, 'd'), (1, 'F')):
        out.update(line([(x + s_ * 2, top + 6), (x + s_ * 2, D)], t[c]))
    for y in range(top + 6, top + 10):
        for dx in (-1, 0, 1):
            out[(x + dx, y)] = t['C'] if dx > 0 else t['k'] if dx < 0 else t['c']
    out.update(moved(head(who), x - 2, top))
    return {p: c for p, c in out.items() if p[1] < W}


def sitter(who, x, D, arms, way=0):
    """A friend sitting on the boards facing us, feet over the edge; arms: rest, up or clap."""
    t = tones(who)
    out = {}
    for s, c in ((-1, 'd'), (1, 'F')):
        out.update(line([(x + s, D + 1), (x + s, D + 4)], t[c]))
        out[(x + s * 2 if s > 0 else x + s, D + 4)] = t[c]
    for y in range(D - 4, D + 1):                        # sitting on the boards: the seat is on the deck's row
        for dx in (-2, -1, 0, 1, 2):
            out[(x + dx, y)] = t['C'] if dx > 0 else t['k'] if dx == -2 and y < D else t['c']
    if arms == 'rest':
        out.update(line([(x - 3, D - 3), (x - 3, D - 1)], t['d']))
        out.update(line([(x + 3, D - 3), (x + 3, D - 1)], t['F']))
    elif arms == 'up':
        out.update(line([(x - 3, D - 4), (x - 4, D - 6), (x - 5, D - 8)], t['d']))
        out.update(line([(x + 3, D - 4), (x + 4, D - 6), (x + 5, D - 8)], t['F']))
    elif arms == 'clap':
        out.update(line([(x - 3, D - 4), (x - 2, D - 6), (x, D - 7)], t['d']))
        out.update(line([(x + 3, D - 4), (x + 2, D - 6), (x + 1, D - 7)], t['F']))
    hd = head(who)
    out.update(moved(hd, x - 2 + way, D - 10))
    return out


# ---- the story, in poses of two frames

POSE_OF = {}
_RUN = [('stand', 30, 0, False), ('ready', 31, 0, False), ('runA', 34, 0, False), ('runB', 38, 1, False),
        ('runA', 42, 0, False), ('leap', 46, 3, False)]
for _i, _p in enumerate(_RUN):
    POSE_OF[_i] = ('fig',) + _p
POSE_OF[6] = ('tuck', 49, -10)
POSE_OF[7] = ('tuck', 51, -4)
POSE_OF[15] = ('swim', 51, False)
POSE_OF[16] = ('swim', 46, True)
POSE_OF[17] = ('climb', 0)
POSE_OF[18] = ('climb', 1)
POSE_OF[19] = ('fig', 'stand', 41, 0, True)
POSE_OF[20] = ('fig', 'walkA', 38, 0, True)
POSE_OF[21] = ('fig', 'walkB', 35, 0, True)
POSE_OF[22] = ('fig', 'walkA', 32, 0, True)
POSE_OF[23] = ('fig', 'stand', 30, 0, False)
SPLASH_AT = 51
# the crown in each pose: (how tall, how wide, how pale); then the rings: (radius, strength)
CROWN = {8: (0.4, 0.65, 0), 9: (1.0, 1.0, 0), 10: (1.0, 1.06, 0), 11: (0.55, 1.1, 1), 12: (0.0, 1.0, 1)}
RINGS = {12: [(6, 0.62)], 13: [(9, 0.56)], 14: [(12, 0.46)], 15: [(15, 0.34), (8, 0.26)],
         16: [(18, 0.22), (11, 0.18)], 17: [(14, 0.10)]}
# a red maple leaf afloat, rocked by the rings as they pass: (pose: rows up)
LEAF_AT = {False: (59, 56), True: (59, 49)}
BOB = {15: 1, 16: 1}
CHEER = {9: 'up', 10: 'up', 11: 'up', 12: 'rest'}
CLAP = {10: 'clap', 11: 'clap', 12: 'clap'}

SPRAY = ('#FFF4DC', '#F4DEC4', '#CDC2DC', '#A6A2C8')


# the crown's tongues at full height: (foot's column, tip's column, tip's height, thickness)
TONGUES = ((-2, -7, 8, 1.3), (-1, -4, 11, 1.2), (0, -1, 13, 1.6), (1, 3, 12, 1.3), (2, 7, 9, 1.3), (1, 5, 6, 1.0))
DROPS = ((-8, 8), (-6, 12), (-2, 16), (3, 15), (6, 12), (9, 7), (-4, 14))


def crown(cx, W, stage):
    """The cannonball's crown: tongues of water that rise from a mound and lean out, with a few drops. Lit by the
    low sun: cream in the middle, the lake's own lavender at the edges and the foot."""
    tall, wide, pale = stage
    deep = {}

    def dab(x, y, r):
        for b in range(math.floor(y - r), math.ceil(y + r) + 1):
            for a in range(math.floor(x - r), math.ceil(x + r) + 1):
                v = r - math.hypot(a - x, b - y)
                if v >= -0.2 and b <= W:
                    deep[(a, b)] = max(deep.get((a, b), -9), v)
    mound = 6.5 * wide
    for a in range(-int(mound), int(mound) + 1):
        h = (1.0 + 2.6 * tall) * math.sqrt(max(0.0, 1 - (a / (mound + 0.5)) ** 2))
        for b in range(int(round(h)) + 1):
            deep[(cx + a, W - b)] = max(deep.get((cx + a, W - b), -9), min(h - b, mound - abs(a)) * 0.6)
    if tall > 0:
        for fx, tx, th, r in TONGUES:
            ax, ay = cx + fx, W - 2
            ex, ey = cx + tx * wide, W - th * tall
            mx, my = ax + (ex - ax) * 0.2, ay + (ey - ay) * 0.75
            for i in range(25):
                u = i / 24
                dab((1 - u) ** 2 * ax + 2 * u * (1 - u) * mx + u * u * ex,
                    (1 - u) ** 2 * ay + 2 * u * (1 - u) * my + u * u * ey, r * (1 - 0.45 * u))
    out = {}
    for (x, y), v in deep.items():
        side = (x - cx) / 8
        tone = 0 if v > 0.9 and side > -0.3 else 1 if v > 0.35 else 2
        if side < -0.55 or W - y <= 0:
            tone = max(tone, 2)
        out[(x, y)] = SPRAY[min(3, tone + pale)]
    if tall >= 1:
        for dx, dy in DROPS:
            out[(cx + round(dx * wide), W - dy)] = SPRAY[1 + pale if dx > -3 else 2]
    for dx in range(-int(9 * wide), int(9 * wide) + 1):  # foam where it leaves the water
        out[(cx + dx, W + 1)] = SPRAY[min(3, (1 if abs(dx) < 6 else 2) + pale)]
    return out


def leaf(f, pose, art):
    x, y = LEAF_AT[art]
    y -= BOB.get(pose, 0)
    f.update(stamp(['.rR', 'rrq'], {'r': '#D8502E', 'R': '#F08A3A', 'q': '#8E3A2C'}, x - 1, y - 1))


def rings(f, cx, W, pose, art):
    """Flat rings on the water round where she went in: each a whole ellipse three times as wide as it is deep,
    hidden by the dock and the bank."""
    D = LAY[art]['D']
    for r, a in RINGS.get(pose, []):
        ring = set()
        for i in range(360):
            t = math.radians(i)
            ring.add((round(cx + r * math.cos(t)), round(W + 1 + r / 3.2 * math.sin(t))))
        for x, y in ring:
            if (x, y) in f and y > LAY[art]['H'] + 1 and bank_edge(y, art) + 1 < x and not (y <= D + 4 and x <= DECK_END):
                f[(x, y)] = mix(f[(x, y)], '#FFE6C0', a)


_STILL = {}


CLOUDS = ((34, 7, 13), (46, 4, 9), (40, 11, 7))


def clouds(f):
    """Long thin clouds in the art version's sky, lit gold underneath by the low sun."""
    for cx, cy, half in CLOUDS:
        for x in range(cx - half, cx + half + 1):
            u = abs(x - cx) / half
            f[(x, cy)] = mix(f[(x, cy)], '#FFE6C4', 0.75 if u < 0.8 else 0.4)
            if u < 0.6:
                f[(x, cy + 1)] = mix(f[(x, cy + 1)], '#F4A88E', 0.7)
            if u < 0.35:
                f[(x, cy - 1)] = mix(f[(x, cy - 1)], '#D8C4D8', 0.5)


def foreground(f, art):
    """The art version's near bank: tufts of beach grass and a few fallen maple leaves on the sand."""
    if not art:
        return
    for x0, y0, h in ((1, 63, 6), (5, 63, 4), (9, 63, 5), (14, 63, 3), (22, 63, 4)):
        for i in range(-1, 2):
            for j in range(h - abs(i) * 2):
                put(f, x0 + i + (j // 3) * i, y0 - j, GRASS[1] if i < 1 else GRASS[2] if j > 1 else GRASS[0])
    for x, y, c in ((27, 59, '#E8883A'), (16, 57, '#F0B040')):
        f.update(stamp(['.r', 'rr'], {'r': c}, x, y))


def still(art):
    if art not in _STILL:
        f = backdrop(art)
        if art:
            clouds(f)
        maple(f, art)
        _STILL[art] = f
    return _STILL[art]


def picture(k, art):
    k = k // 2 * 2
    pose = k // 2
    D = LAY[art]['D']
    W = D + 5
    f = dict(still(art))
    water(f, k, art)
    rings(f, SPLASH_AT, W, pose, art)
    leaf(f, pose, art)
    bank(f, art)
    canoe(f, art)
    dock(f, art)
    towels(f, art)
    foreground(f, art)
    lay(f, sitter('older', 4, D, CLAP.get(pose, 'rest'), 1))
    lay(f, sitter('kid', 12, D, CHEER.get(pose, 'rest'), 1))
    got = POSE_OF.get(pose)
    if got and got[0] == 'fig':
        _, name, x, rise, flip = got
        lay(f, moved(figure('swimmer', name, flip, rise), x, D - 1))
    elif got and got[0] == 'tuck':
        lay(f, moved(tuck(), got[1], W + got[2]))
    elif got and got[0] == 'swim':
        lay(f, swimmer_in_water('swimmer', got[1], W, got[2]))
        for dx in range(-4, 5):
            put(f, got[1] + dx, W + 1, SPRAY[2])
    elif got and got[0] == 'climb':
        x = (LADDER[0] + LADDER[1] + 1) // 2
        if got[1]:                                       # out, and sitting a moment on the end of the deck
            lay(f, sitter('swimmer', x, D, 'rest', -1))
        else:
            lay(f, climber('swimmer', x, W, D))
            for dx in range(-3, 4):
                put(f, x + dx, W, SPRAY[2])
    if pose in CROWN:
        stage = CROWN[pose]
        for p, c in crown(SPLASH_AT, W, stage).items():
            put(f, *p, c)
    return {p: c.upper() for p, c in f.items()}


def quiet(x, y):
    """The face's unchanging space: the clock's, and everything above row 28 between the side columns."""
    return near_calm(x, y) or (10 <= x <= 54 and y < 28)


def frames_of(art):
    out = []
    first = picture(0, art)
    for k in range(FRAMES):
        f = picture(k, art)
        if not art:
            moved_ = [p for p, c in f.items() if quiet(*p) and c != first[p]]
            assert not moved_, (k, moved_[:6])
        out.append(f)
    return out


def calm(frames, step=6):
    """Where a pixel would turn lighter, darker and lighter again (or the other way) in three
    frames running, by `step` luma or more each time, one of them takes the colour it has a
    frame before or after, or a neighbour's: the choice that looks most like the pixels round it,
    so that no stray dot is left. (From juneteenth.py.)"""
    n, held = len(frames), 0

    def alike(k, p, c):
        here = rgb(c)
        near = [frames[k].get((p[0] + i, p[1] + j)) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j]
        return sum(sum(abs(a - b) for a, b in zip(here, rgb(q))) < 70 for q in near if q)

    def bad(seq):
        lum = [luma(c) for c in seq]
        turn = [lum[(k + 1) % n] - lum[k] for k in range(n)]
        return [k for k in range(n) if min(abs(turn[(k + i) % n]) for i in range(3)) >= step
                and turn[k] * turn[(k + 1) % n] < 0 and turn[(k + 1) % n] * turn[(k + 2) % n] < 0]
    for p in frames[0]:
        for _ in range(12):
            seq = [f[p] for f in frames]
            now = bad(seq)
            if not now:
                break
            k = now[0]
            best = None
            for to in range(4):
                a = (k + to) % n
                beside = [frames[a].get((p[0] + i, p[1] + j)) for i, j in ((-1, 0), (1, 0), (0, -1), (0, 1))]
                for c in [seq[(a - 1) % n], seq[(a + 1) % n]] + [q for q in beside if q]:
                    trial = seq[:a] + [c] + seq[a + 1:]
                    score = (-len(bad(trial)), alike(a, p, c) - alike(a, p, seq[a]))
                    if c != seq[a] and (best is None or score > best[0]):
                        best = (score, a, c)
            frames[best[1]][p] = best[2]
            held += 1
    return held


def settle(frames, swing=8.0):
    """Where a pixel would brighten twice, or go on, off and on, within FLICKER_SECONDS, a frame there keeps the
    colour of the one before or after: the change that leaves the fewest such places. Returns how many.
    (From juneteenth.py.)"""
    n, held = len(frames), 0
    L = lightness([np.array([[rgb(f[(x, y)]) for x in range(N)] for y in range(N)]) for f in frames])

    def close(li):
        pk, i0 = _peaks(li, swing), int(np.argmin(li))
        return [(a + i0) % n for a, b in zip(pk, pk[1:] + pk[:1]) if len(pk) > 1 and (b - a) % n * SPEED < 1000 / MAX_HZ]

    def alike(k, x, y, c):
        near = [frames[k].get((x + i, y + j)) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j]
        return sum(sum(abs(a - b) for a, b in zip(rgb(c), rgb(q))) < 70 for q in near if q)

    def quick(seq):
        d = [luma(seq[(k + 1) % n]) - luma(seq[k]) for k in range(n)]
        s = [0 if abs(v) < FLICKER_DELTA - 1 else 1 if v > 0 else -1 for v in d]
        return [k for k in range(n) if s[k] and s[(k + 1) % n] == -s[k] and s[(k + 2) % n] == s[k]]
    for y in range(N):
        for x in range(N):
            for _ in range(10):
                seq, li = [f[(x, y)] for f in frames], L[:, y, x]
                at = close(li) + quick(seq)
                if not at:
                    break
                best = None
                for t in range(at[0] - 2, at[0] + 5):
                    for by in (t - 1, t + 1):
                        t_, by_ = t % n, by % n
                        if seq[t_] == seq[by_]:
                            continue
                        new, nl = list(seq), li.copy()
                        new[t_], nl[t_] = seq[by_], li[by_]
                        score = (len(close(nl)) + len(quick(new)), alike(t_, x, y, seq[t_]) - alike(t_, x, y, seq[by_]),
                                 abs(li[t_] - li[by_]))
                        if best is None or score < best[0]:
                            best = (score, t_, by_)
                if best is None:
                    break
                _, t_, by_ = best
                frames[t_][(x, y)] = seq[by_]
                L[t_, y, x] = li[by_]
                held += 1
    return held


_FITTED = {}


def all_frames():
    """Both versions' frames, fitted to one set of colours and then calmed, in that order."""
    if not _FITTED:
        for art in (False, True):
            _FITTED[art] = frames_of(art)
        fit_palette(_FITTED[False] + _FITTED[True], 236, keep={sky(y, False).upper() for y in range(30)})
        for art, frames in _FITTED.items():
            print('art' if art else 'face', 'pixels held back:', calm(frames, 12), '+', settle(frames))
    return _FITTED


# ---- composed frames into a version (from juneteenth.py)

def still_and_moving(frames):
    keys = set().union(*frames)
    st = {p: frames[0][p] for p in keys if all(p in f and f[p] == frames[0][p] for f in frames)}
    moving = [{p: c for p, c in f.items() if p not in st} for f in frames]
    return st, moving


def press(v, frames, name='motion', role='anim'):
    """Pixels the same in every frame go into the still scene as fixed colours, the ones that
    change into one layer `name`. On the face nothing is printed in the clock's space, and a
    changing pixel beside it (paint_kit.near_calm) is refused."""
    st, moving = still_and_moving(frames)
    for (x, y), c in st.items():
        if v.free(x, y):
            v.base.put(x, y, C(c))
    if not v.art:
        near = sorted({p for f in moving for p in f if near_calm(*p)})
        if near:
            raise ValueError(f'{name}: {len(near)} pixels change beside the clock on the face, e.g. {near[:6]}')
    if any(moving):
        v.anim(name, moving, role=role, lit=False)
    return st, moving


def paint(v):
    """The face's backdrop is its first frame over the whole panel (the clock's space shows only that sky); everything
    else is pressed over it. The art version has no backdrop."""
    frames = all_frames()[v.art]
    if not v.art:
        for p, c in frames[0].items():
            if paint_kit.in_calm(*p):
                assert all(f[p] == c for f in frames), p
            v.back.put(*p, C(c))
    press(v, frames, name='swim')


# ---- checks (from juneteenth.py)

def lightness(frames):
    a = np.stack(frames).astype(float) / 255.0
    lin = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    y = lin @ np.array([0.2126, 0.7152, 0.0722])
    f = np.where(y > 216 / 24389, np.cbrt(y), (24389 / 27 * y + 16) / 116)
    return 116 * f - 16


def _peaks(seq, swing):
    n = len(seq)
    if seq.max() - seq.min() < swing:
        return []
    i0 = int(np.argmin(seq))
    peaks = []
    rising, ext, ext_s = True, seq[i0], 0
    for s in range(1, n + 1):
        val = seq[(i0 + s) % n]
        if rising:
            if val > ext:
                ext, ext_s = val, s
            elif val < ext - swing:
                peaks.append(ext_s)
                rising, ext, ext_s = False, val, s
        else:
            if val < ext:
                ext, ext_s = val, s
            elif val > ext + swing:
                rising, ext, ext_s = True, val, s
    return peaks


def blink_report(scene, frames, swing=8.0):
    """How fast the pixels blink (one over the shortest time between two peaks of `swing` L*),
    how many are over MAX_HZ, and the biggest share of the panel that jumps 20 L* in a step."""
    n = len(frames)
    step = scene.get('speed_ms', 150) / 1000.0
    L = lightness(frames)
    rates = np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            pk = _peaks(L[:, y, x], swing)
            if len(pk) >= 2:
                gaps = [b - a for a, b in zip(pk, pk[1:])] + [n - pk[-1] + pk[0]]
                rates[y, x] = 1.0 / (min(gaps) * step)
            elif pk:
                rates[y, x] = 1.0 / (n * step)
    jumps = [float((np.abs(L[(k + 1) % n] - L[k]) >= 20).mean()) for k in range(n)]
    changes = [float(np.any(frames[(k + 1) % n] != frames[k], axis=2).mean()) for k in range(n)]
    y, x = np.unravel_index(int(np.argmax(rates)), rates.shape)
    return {'fastest_hz': float(rates[y, x]), 'where': (int(x), int(y)) if rates[y, x] else None,
            'over': int((rates > MAX_HZ + 1e-9).sum()), 'flash': max(jumps), 'step': max(changes)}


def flicker_report(scene, frames, delta=FLICKER_DELTA, seconds=FLICKER_SECONDS):
    """The library's flicker.py rule: every pixel whose luma goes on, off and on again, each
    change at least `delta`, in under `seconds`, round the loop. Empty is a pass."""
    dt = scene.get('speed_ms', 150) / 1000.0
    lum_ = [0.299 * f[..., 0].astype(float) + 0.587 * f[..., 1] + 0.114 * f[..., 2] for f in frames]
    n = len(lum_)
    steps = np.stack([lum_[(k + 1) % n] - lum_[k] for k in range(n)])
    out = {}
    ys, xs = np.nonzero(np.abs(steps).max(axis=0) >= delta)
    for y, x in zip(ys, xs):
        turns = []
        for k in range(n):
            d = steps[k, y, x]
            if abs(d) >= delta and (not turns or turns[-1][1] != np.sign(d)):
                turns.append((k, np.sign(d)))
        if len(turns) >= 2 and turns[0][1] == turns[-1][1]:
            turns = turns[1:]
        if len(turns) < 3:
            continue
        ks = [k for k, _ in turns] + [k + n for k, _ in turns]
        best = min((ks[i + 2] - ks[i]) * dt for i in range(len(turns)))
        if best < seconds:
            out[(int(x), int(y))] = best
    return out


def text_contrast(text=TEXT):
    """The clock's and the date's least contrast with the sky in their own rows."""
    f = all_frames()[False][0]
    return tuple(min(contrast(rgb(c), rgb(f[(x, y)])) for y in rows for x in range(12, 53))
                 for c, rows in zip(text, (range(5, 18), range(17, 25))))


def build(n=FRAMES, speed_ms=SPEED):
    bg = sky(0, False)
    path, problems, code = paint_kit.build(SLUG, paint, META, TEXT, bg, n=n, speed_ms=speed_ms)
    found = []
    cl, dt = text_contrast()
    print(f'text on the sky: clock {TEXT[0]} {cl:.2f}:1, date {TEXT[1]} {dt:.2f}:1')
    if min(cl, dt) < MIN_TEXT_CONTRAST:
        found.append(f'text contrast {min(cl, dt):.2f}:1 under {MIN_TEXT_CONTRAST}:1')
    for name, rel in (('face', 'scene.json'), ('art', os.path.join('art', 'scene.json'))):
        with open(os.path.join(DESIGNS, SLUG, rel)) as fh:
            sc = json.load(fh)
        fr = render_frames(dict(sc, device_text=[]))
        mean = float(np.mean(0.299 * fr[0][..., 0] + 0.587 * fr[0][..., 1] + 0.114 * fr[0][..., 2]))
        print(f'{name} frame 0 mean luma {mean:.1f}')
        if not 85 <= mean <= 140:
            found.append(f'{name}: frame 0 mean luma {mean:.0f} outside 85-140')
        r = blink_report(sc, fr)
        print(f"{name} blinks: fastest {r['fastest_hz']:.2f} Hz at {r['where']}, {r['over']} px over {MAX_HZ:g} Hz; "
              f"biggest step {100 * r['step']:.1f}% of the panel changes, {100 * r['flash']:.1f}% jumps 20 L*")
        if r['over']:
            found.append(f"{name}: {r['over']} px blink faster than {MAX_HZ:g} Hz")
        if r['flash'] > FLASH_SHARE:
            found.append(f"{name}: {100 * r['flash']:.0f}% of the panel jumps in one step (a flash)")
        fl = flicker_report(sc, fr)
        if fl:
            worst = min(fl, key=fl.get)
            found.append(f'{name}: {len(fl)} px flicker on-off-on in under {FLICKER_SECONDS:g} s, worst {worst}')
        print(f'{name} flicker:', f'{len(fl)} px' if fl else 'none')
    print('last swim checks:', found or 'clean')
    return path, problems + found, code


# ---- review views (from juneteenth.py)

def _frames(version):
    rel = 'scene.json' if version == 'face' else os.path.join('art', 'scene.json')
    with open(os.path.join(DESIGNS, SLUG, rel)) as fh:
        return render_frames(json.load(fh))


def _label(im, text, x, y):
    ImageDraw.Draw(im).text((x, y), text, fill=(200, 200, 200))


def key_frames(keys, version='face', scale=8, name=None, frames=None):
    """The listed frames at `scale`, four to a row, numbered, as zoom-moments-<version>.png."""
    fr = frames or _frames(version)
    side = N * scale
    sheet = Image.new('RGB', (4 * (side + 8) - 8, -(-len(keys) // 4) * (side + 16)), (36, 36, 36))
    for i, k in enumerate(keys):
        im = Image.fromarray(fr[k % len(fr)].astype('uint8')).resize((side, side), Image.NEAREST)
        x, y = i % 4 * (side + 8), i // 4 * (side + 16)
        sheet.paste(im, (x, y + 16))
        _label(sheet, f'{version} frame {k % len(fr)}', x + 2, y + 2)
    out = os.path.join(DESIGNS, SLUG, name or f'zoom-moments-{version}.png')
    sheet.save(out)
    return out


def seam_view(version='face', scale=8):
    fr = _frames(version)
    n = len(fr)
    return key_frames([n - 2, n - 1, 0, 1], version, scale, f'seam-{version}.png', fr)


def panel_view(frames=(0, 20)):
    """The face and the art version at 1x and 2x on a dark ground."""
    face, art = _frames('face'), _frames('art')
    rows = len(frames)
    w = 2 * (N + 16) + 2 * (2 * N + 16) + 16
    sheet = Image.new('RGB', (w, rows * (2 * N + 24) + 24), (24, 24, 24))
    for r, k in enumerate(frames):
        x, top = 16, 24 + r * (2 * N + 24)
        for scale in (1, 2):
            for im in (face[k], art[k]):
                sheet.paste(Image.fromarray(im.astype('uint8')).resize((N * scale, N * scale), Image.NEAREST), (x, top))
                x += N * scale + 16
        _label(sheet, f'frame {k}', 16, top - 12)
    _label(sheet, '1x face, art   2x face, art', 16, 2)
    out = os.path.join(DESIGNS, SLUG, 'panel.png')
    sheet.save(out)
    return out


def crop_view(box, frames, version='face', scale=8, name=None):
    fr = _frames(version)
    x0, y0, x1, y1 = box
    w, h = (x1 - x0 + 1) * scale, (y1 - y0 + 1) * scale
    sheet = Image.new('RGB', (len(frames) * (w + 8) - 8, h + 16), (36, 36, 36))
    for i, k in enumerate(frames):
        crop = Image.fromarray(fr[k % len(fr)][y0:y1 + 1, x0:x1 + 1].astype('uint8'))
        sheet.paste(crop.resize((w, h), Image.NEAREST), (i * (w + 8), 16))
        _label(sheet, f'{version} {k % len(fr)}', i * (w + 8) + 2, 2)
    out = os.path.join(DESIGNS, SLUG, name or f'crop-{version}.png')
    sheet.save(out)
    return out


def every_frame(version='face', scale=3, across=8):
    fr = _frames(version)
    side = N * scale + 4
    sheet = Image.new('RGB', (across * side, -(-len(fr) // across) * (side + 12)), (36, 36, 36))
    for k, im in enumerate(fr):
        x, y = k % across * side, k // across * (side + 12)
        sheet.paste(Image.fromarray(im.astype('uint8')).resize((N * scale, N * scale), Image.NEAREST), (x, y + 12))
        _label(sheet, str(k), x + 2, y)
    out = os.path.join(DESIGNS, SLUG, f'frames-{version}.png')
    sheet.save(out)
    return out


KEYS = (0, 6, 10, 14, 18, 26, 34, 36)


def review():
    out = [key_frames(KEYS, 'face'), key_frames(KEYS, 'art'), seam_view('face'), seam_view('art'),
           every_frame('face'), every_frame('art'), panel_view((0, 12, 20))]
    print('review:', ', '.join(out))
    return out


if __name__ == '__main__':
    _, problems, code = build()
    review()
    finish(problems, code)
