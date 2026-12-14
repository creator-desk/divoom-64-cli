"""ice-hotel: Ice Hotel, a design of the Québec series.

The picture. Inside a room of a hotel carved from ice and packed snow, at night. We stand at the foot of the room and
look along a short barrel vault: arched ribs of clear ice step back toward the end wall, the packed snow between them
lit blue from within the walls, darker toward the crown. The end wall is clear ice carved with a flowing relief of
waves, glowing most behind the bed. On the left a frosted doorway opens on the snowy night; on the right a niche glows
blue. A big ice chandelier hangs on a short chain from the crown in the middle: curved arms of clear ice round a
bowl of prisms, an upright prism on each arm's end and short drops below. Below it,
against the end wall, stands the bed: a block of clear ice lit from within, a thick pale wooden frame on it, plain
grey-brown fur throws and two pale pillows on top, under a carved ice headboard. Beside it on a small ice table two
candles burn in glass, unequal, and their warm light lies on the furs, the table and the snow.

Something alive. The candles' flames flicker softly; frost glints travel slowly over the vault; a wisp of mist drifts
in at the doorway and fades.

The story, once a loop (48 frames at 200 ms), told in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds. Frame 0: the room glows blue, the candles lit. A slow wave of light moves
out through the ice from the end wall: the blue warms toward violet and returns (`stage`). As it passes, the
chandelier's prisms catch the light one after another, a slow sparkle running round them; a few frost glints creep
along the ribs; the mist comes in at the door and fades. Everything is back at frame 0 at the join.

How it is drawn. The room is one perspective: a pixel's ray from the eye meets the vault, the walls or the floor at a
depth `s` (1 at the end wall, larger toward us), and that depth places the ribs, the light and the shade. The ice and
snow take their colour from two ramps each (blue and violet), brought near to one another in brightness, so the wave
changes the light's colour and hardly its strength. The bed is boxes in the same perspective. The chandelier's bowl is
filled with the far prisms, so its stem never shows through the ring as a letter, and no hole is left in it to read
as an eye.

The face. The clock and the date sit on the still dark crown of the vault, in cream and apricot. The chandelier hangs
lower, below row 28, just above the headboard; nothing changes above row 28 between x 10 and 54, and the wave fades
out over four pixels before it.

Ramps: the series' qc_snow, qc_window and qc_lamp (from dufferin_slide.py), the ice of qc_icepalace_blue and _violet
(from carnaval_ice_palace.py), and this design's qc_icehotel_*.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, noise, vnoise, smoothstep  # noqa: E402

SLUG = 'ice-hotel'
FRAMES, SPEED = 48, 200
META = {"title": "Ice Hotel", "category": "creative",
        "description": "Inside a room carved from ice and snow: blue light glows in the vaulted walls, an ice "
                       "chandelier sparkles over a bed of ice under soft furs, and two candles flicker. "
                       "#quebec #winter #pixelart"}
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
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
})

# ---- the ice of the series (from carnaval_ice_palace.py): blue and violet brought near in brightness

ICE_KEYS = {
    'blue':   ['#0E1858', '#1A3696', '#2862CC', '#5498EA', '#A4D0FA', '#EAF6FF'],
    'violet': ['#1A0E5A', '#40229A', '#7442CC', '#A47CEA', '#D2B8FA', '#F6EEFF'],
    'teal':   ['#062656', '#0C5486', '#168EAE', '#48C6CA', '#A2ECE2', '#EAFFFA'],
}
pk.register_ramps({f'qc_icepalace_{k}': pk.make_ramp([near_luma(c, luma(b), .6) for c, b in zip(v, ICE_KEYS['blue'])])
                   for k, v in ICE_KEYS.items()})

# ---- this design's materials

SNOW_KEYS = {
    # packed snow of the vault and floor, lit blue from inside the walls: deep crown to the pale foot of a wall
    'blue':   ['#0C1450', '#18266E', '#2A4092', '#4A68B8', '#8AA4DC', '#D4E2F6'],
    'violet': ['#160E52', '#2A1C74', '#46329A', '#6E56C0', '#A896E0', '#E4DCF8'],
}
pk.register_ramps({f'qc_icehotel_snow_{k}': pk.make_ramp([near_luma(c, luma(b), .7)
                                                          for c, b in zip(v, SNOW_KEYS['blue'])])
                   for k, v in SNOW_KEYS.items()})
pk.register_ramps({
    # the bed's frame: pale birch, lilac in the blue light, honey by the candles
    'qc_icehotel_wood': pk.make_ramp(['#2A2050', '#5A4668', '#94767A', '#C8A48E', '#ECCFAE', '#FFF0D6']),
    # the fur throws: plain grey-brown, soft
    'qc_icehotel_fur':  pk.make_ramp(['#1C1838', '#33293F', '#4E3F4C', '#6E5C5E', '#927C72', '#B8A28E', '#DCC8B0']),
    # the pillows and a folded wool blanket: off-white, lilac in shade
    'qc_icehotel_wool': pk.make_ramp(['#3A3A78', '#6A6A9E', '#A4A0C4', '#D4CCDA', '#F2EAE6', '#FFFAF2']),
    # the night through the door
    'qc_icehotel_night': pk.make_ramp(['#0A0E3C', '#141C56', '#222E70', '#3A4A8E', '#6A7CB6', '#B8C4E6']),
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


# ---- the room's perspective

VPY = {True: 28.0, False: 31.0}       # the eye's level on each version: lower on the face, under the clock
VP = (32.0, 28.0)                     # the eye's level and middle, set by use()
HALF = 20.0                           # half the room's width at the end wall, in pixels
SPRING = -3.0                         # the vault springs this far above the eye at the end wall
RISE = 17.0                           # the vault's rise over its springing at the end wall
FLOOR = 20.0                          # the floor this far below the eye at the end wall
RIBS = (1.0, 1.19, 1.42, 1.70)        # the depths of the ice ribs
RIB_W = 0.055


def hit(x, y):
    """Where the ray through pixel (x, y) meets the room: (kind, s, u, v) with s the depth (1 at the end wall) and
    (u, v) the point in the end wall's own units, or ('end', 1, u, v) for the end wall itself."""
    dx, dy = x + .5 - VP[0], y + .5 - VP[1]
    best = None
    # walls
    if abs(dx) > 1e-6:
        s = abs(dx) / HALF
        v = dy / s
        if SPRING <= v <= FLOOR and s >= 1:
            best = ('wall', s)
    # floor
    if dy > 0:
        s = dy / FLOOR
        if abs(dx / s) <= HALF and s >= 1:
            best = ('floor', s) if best is None or s < best[1] else best
    # vault: (dx t / HALF)^2 + ((dy t - SPRING) / RISE)^2 = 1, t = 1 / s
    a = (dx / HALF) ** 2 + (dy / RISE) ** 2
    b = -2 * dy * SPRING / RISE ** 2
    c = (SPRING / RISE) ** 2 - 1
    disc = b * b - 4 * a * c
    if a > 0 and disc >= 0:
        t = (-b + math.sqrt(disc)) / (2 * a)
        if t > 0:
            s = 1 / t
            if dy / s < SPRING and s >= 1:
                best = ('vault', s) if best is None or s < best[1] else best
    if best is None:
        return 'end', 1.0, dx, dy
    kind, s = best
    return kind, s, dx / s, dy / s


def project(u, v, s):
    return VP[0] + u * s, VP[1] + v * s


_HITS = {}
_ART = [True]


def use(art):
    """Set the eye for a version."""
    global VP
    VP = (32.0, VPY[art])
    _ART[0] = art


def hits():
    art = _ART[0]
    if art not in _HITS:
        _HITS[art] = {(x, y): hit(x, y) for y in range(N) for x in range(N)}
    return _HITS[art]


def end_wall_top(u):
    """The row (in the end wall's units, v) of the end wall's arch at u."""
    q = max(0.0, 1 - (u / HALF) ** 2)
    return SPRING - RISE * math.sqrt(q)


# ---- coverage painting

def cover(fn, x0, y0, x1, y1, ss=4):
    """{(x, y): coverage} of the region where fn(px, py) is true, supersampled ss x ss."""
    out = {}
    for y in range(max(0, int(y0)), min(N, int(y1) + 1)):
        for x in range(max(0, int(x0)), min(N, int(x1) + 1)):
            n = 0
            for j in range(ss):
                for i in range(ss):
                    if fn(x + (i + .5) / ss, y + (j + .5) / ss):
                        n += 1
            if n:
                out[(x, y)] = n / ss / ss
    return out


def quad(p):
    """A point-in-convex-quad test for four corners in order."""
    def inside(px, py):
        sign = 0
        for i in range(4):
            ax, ay = p[i]
            bx, by = p[(i + 1) % 4]
            c = (bx - ax) * (py - ay) - (by - ay) * (px - ax)
            if c != 0:
                if sign == 0:
                    sign = 1 if c > 0 else -1
                elif (c > 0) != (sign > 0):
                    return False
        return True
    return inside


# ---- the light wave and the materials

def stage(b, phase):
    """How far the wave has come at a pixel of `phase` (0 at the end wall, 1 at the front): 0 blue, 1 violet, back to
    0, in quarter steps."""
    t = smoothstep((b - 6 - 6 * phase) / 5.0) - smoothstep((b - 16 - 6 * phase) / 5.0)
    return round(t * 4) / 4


def ice(st, step):
    c = mix(ramp('qc_icepalace_blue', step), ramp('qc_icepalace_violet', step), st)
    g = luma(c)
    return hexc([max(0, min(255, g + (v - g) * (1 + .7 * st * (1 - st)))) for v in rgb(c)])


def snow(st, step):
    c = mix(ramp('qc_icehotel_snow_blue', step), ramp('qc_icehotel_snow_violet', step), st)
    g = luma(c)
    return hexc([max(0, min(255, g + (v - g) * (1 + .7 * st * (1 - st)))) for v in rgb(c)])


# ---- the geometry of each version

GEOM = {
    # chandelier: centre x, the chain's top row, and its tiers as (row, radius); its last drop's rows
    # chandelier: centre x, the stem's foot (hub) row, the ring's row, its radii, the number of arms
    True: dict(chain=0, chand=(32.5, 19, 14, 8.0, 2.6, 7), head=4.0),
    False: dict(chain=25, chand=(32.5, 34, 31, 6.6, 1.9, 7), head=6.5),
}

BED = dict(u=10.0, s0=1.0, s1=1.5, top=12.2, rail=12.9, base=14.5)
TABLE = dict(u0=11.8, u1=15.6, s0=1.03, s1=1.17, top=14.0)
DOOR = dict(s0=1.12, s1=1.56, top=1.0, arch=3.0)
NICHE = dict(s0=1.20, s1=1.40, v0=0.0, v1=9.0)


def candle_centre():
    x, y = project((TABLE['u0'] + TABLE['u1']) / 2, TABLE['top'] - 3.5, (TABLE['s0'] + TABLE['s1']) / 2)
    return x, y


def candle_warmth(x, y):
    """How much of the candles' warm light falls on (x, y), 0..1."""
    cx, cy = candle_centre()
    d2 = ((x + .5 - cx) / 16.0) ** 2 + ((y + .5 - cy) / 12.0) ** 2
    return math.exp(-d2 * 1.8)


def face_limit(x, y):
    """On the face, the darkest the crown must be behind the clock and the date: a step limit that eases off away
    from the text, so no box shows."""
    return 1.8 + .45 * max(0, y - 23) + .45 * max(0, abs(x + .5 - 31.5) - 14)


def relief(u, v, art):
    """The carved relief on the end wall: a few flowing waves of uneven spacing. +1 a wave's lit lip, -1 its
    shaded groove, 0 plain ice."""
    w = v + 2.4 * math.sin(u / 4.6 + .9) + 1.2 * math.sin(u / 2.3 + v / 6.0) + .8 * math.sin(u / 11.0)
    for c, lip in ((-12.5, 1.4), (-7.0, 1.0), (-1.2, 1.2), (5.2, 1.0), (10.5, 1.2), (15.6, 1.0)):
        d = w - c
        if 0 <= d < lip:
            return 1
        if lip <= d < lip + 1.1:
            return -1
    return 0


_ROOM = {}


def room(art):
    if art not in _ROOM:
        _ROOM[art] = room_map(art)
    return _ROOM[art]


def room_map(art):
    """{(x, y): ('ice'|'snow', step, phase)} for the room's shell: the end wall, the vault and walls with their ribs,
    and the floor. phase: how far the pixel is from the end wall, for the light wave."""
    H = hits()
    M = {}
    for (x, y), (kind, s, u, v) in H.items():
        phase = min(1.0, (s - 1) / .7)
        if kind == 'end':
            # the end wall: clear ice, glowing most low and toward the middle, behind the bed
            glow = math.exp(-((u / 16.0) ** 2) - ((v - 11) / 13.0) ** 2)
            step = 2.6 + 3.6 * glow + .7 * (vnoise(u * .9, v * .9, 6, 11) - .5)
            r = relief(u, v, art)
            step += 1.3 * r * smoothstep((v - SPRING + 4) / 6)
            top = end_wall_top(u)
            if v < top + 1.1:             # the end rib's lit inner edge
                step = max(step, 7.2)
            M[(x, y)] = ('ice', step, 0.0)
        elif kind in ('vault', 'wall'):
            near = min(RIBS, key=lambda r: abs(s - r))
            if kind == 'wall':
                height = (v - SPRING) / (FLOOR - SPRING)
                step = 4.6 + 1.8 * height
            else:
                ang = math.acos(max(-1, min(1, u / HALF))) / math.pi     # 0 right springing, .5 crown, 1 left
                crown = 1 - abs(ang - .5) * 2
                step = 4.4 - 3.0 * crown
            step += .6 * (vnoise(s * 30, v * .8 + u * .3, 3, 5) - .5)
            step -= 1.3 * (s - 1)
            mat = 'snow'
            if abs(s - near) < RIB_W:
                mat = 'ice'
                step = step + 2.6 + (1.6 if s - near < -RIB_W * .25 else -.2)
            M[(x, y)] = (mat, step, phase)
        else:
            step = 5.6 - 2.6 * (s - 1) + .6 * (vnoise(x * .5, s * 20, 4, 7) - .5)
            foot = VP[1] + FLOOR * BED['s1']
            step += 1.8 * math.exp(-((x + .5 - VP[0]) / 13.0) ** 4 - ((y + .5 - foot) / 2.6) ** 2) * (y + .5 > foot)
            M[(x, y)] = ('snow', step, phase)
    if not art:
        for (x, y), (m, st, ph) in M.items():
            M[(x, y)] = (m, min(st, face_limit(x, y)), ph)
    return M


def still_fade(x, y, art):
    """1 where the light may change, 0 beside the clock on the face, easing over four pixels between."""
    if art:
        return 1.0
    side = max(0, 9 - x, x - 55)
    return min(1.0, max(side / 4, (y - 27) / 4 if y > 27 else 0))


def shell(im, art, b):
    for (x, y), (m, step, ph) in room(art).items():
        f = still_fade(x, y, art)
        st = round(stage(b, ph) * f * 4) / 4
        c = ice(st, step + .5 * st) if m == 'ice' else snow(st, step + .5 * st)
        put(im, x, y, c)


# ---- the door and the niche

def wall_cells(box, left):
    """{(x, y): (t along the opening 0..1, height 0..1 from its top)} for an arched opening in a side wall."""
    H = hits()
    out = {}
    for (x, y), (kind, s, u, v) in H.items():
        if kind != 'wall' or (u < 0) != left:
            continue
        if box['s0'] <= s <= box['s1']:
            t = (s - box['s0']) / (box['s1'] - box['s0'])
            top = box.get('top', box.get('v0')) - box.get('arch', 2.0) * math.sqrt(max(0, 1 - (2 * t - 1) ** 2))
            bottom = box.get('v1', FLOOR)
            if top <= v <= bottom:
                out[(x, y)] = (t, (v - top) / (bottom - top))
    return out


_DOOR, _NICHE = {}, {}


def door_cells():
    art = _ART[0]
    if art not in _DOOR:
        _DOOR[art] = wall_cells(DOOR, True)
    return _DOOR[art]


def niche_cells():
    art = _ART[0]
    if art not in _NICHE:
        _NICHE[art] = wall_cells(NICHE, False)
    return _NICHE[art]


def outside(x, y):
    """What the doorway shows: the snowy evening. Deep blue sky with a rose band low down, a far line of snowy spruce
    tops in dusk blue, and a field of snow lit pink and lilac."""
    trees = VP[1] + 5 + 1.2 * math.sin(x * 1.3 + .4) + .8 * math.sin(x * .55)
    field = VP[1] + 8
    if y < trees:
        t = smoothstep((y - (VP[1] - 6)) / 10)
        return ramp('qc_dusk', 1.4 + 3.8 * t)
    if y < field:
        return ramp('qc_snow', 1.6 + .5 * (y - trees))
    t = (y - field) / 22
    return ramp('qc_snow', 6.2 - 3.0 * t + .5 * (vnoise(x, y * 2, 3, 9) - .5))


pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
})


def door(im, art):
    cells = door_cells()
    for (x, y) in cells:
        put(im, x, y, outside(x, y))
    rim = set()
    for (x, y) in cells:
        for dx, dy in ((1, 0), (-1, 0), (0, -1), (1, -1)):
            q = (x + dx, y + dy)
            if q not in cells and 0 <= q[0] < N and 0 <= q[1] < N:
                rim.add(q)
    for q in rim:
        put(im, *q, ice(0, 8.0), .9)


def niche(im, art):
    cells = niche_cells()
    for (x, y), (t, h) in cells.items():
        put(im, x, y, ramp('qc_icepalace_teal', 4.4 + 3.6 * (1 - abs(h - .5) * 2) ** .7 * (1 - .4 * t)))
    for (x, y) in cells:
        for dx, dy in ((1, 0), (-1, 0), (0, -1)):
            q = (x + dx, y + dy)
            if q not in cells and 0 <= q[0] < N:
                put(im, *q, ice(0, 7.6), .8)


# ---- the bed, the table and the candles

def bed(im, art):
    """The bed in the room's perspective: ice headboard, fur throws and pillows on top, the wooden rail, the ice base
    lit from within."""
    B = BED
    u, s0, s1 = B['u'], B['s0'], B['s1']
    head = GEOM[art]['head']
    # the headboard: a slab of ice against the end wall, round-shouldered, with a carved border
    hx0, hx1 = VP[0] - u - .4, VP[0] + u + .4
    hy0, hy1 = VP[1] + head, VP[1] + B['top'] + .5

    def head_in(px, py):
        if not (hx0 <= px <= hx1 and hy0 <= py <= hy1):
            return False
        r = 1.6
        cx = min(max(px, hx0 + r), hx1 - r)
        return math.hypot(px - cx, min(0, py - (hy0 + r))) <= r
    joints = (VP[0] - 3.5, VP[0] + 4.5)
    for (x, y), a in cover(head_in, hx0 - 1, hy0 - 1, hx1 + 1, hy1 + 1).items():
        dy = y + .5 - hy0
        block = sum(x + .5 > j for j in joints)
        step = 4.6 + (.7, 1.3, .4)[block] + 1.0 * (1 - abs(x + .5 - VP[0]) / u) - .5 * dy / (hy1 - hy0)
        if any(abs(x + .5 - j) < .6 for j in joints) and dy > 1:
            step = 7.0                    # the packed-snow joint between two blocks
        if dy < 1.0:
            step = 8.6
        elif x + .5 < hx0 + 1:
            step = 7.4
        put(im, x, y, ice(0, step), a)
    # the ice base: its front face, lit from within, brighter at its top
    fx0, fy0 = project(-u, B['base'], s1)
    fx1, fy1 = project(u, FLOOR, s1)
    for (x, y), a in cover(lambda px, py: fx0 <= px <= fx1 and fy0 <= py <= fy1, fx0 - 1, fy0 - 1, fx1 + 1,
                           fy1 + 1).items():
        t = (y + .5 - fy0) / (fy1 - fy0)
        cx = (x + .5 - VP[0]) / (fx1 - VP[0])
        step = 7.4 - 3.0 * t - 1.4 * cx * cx + .9 * (vnoise(x * 1.4, y * .6, 3, 21) - .5)
        if y + .5 > fy1 - 1:
            step = 2.6
        elif x + .5 < fx0 + 1:
            step += 1.2
        put(im, x, y, ice(0, step), a)
    # the top: fur throws, lying in long soft folds, lighter toward us
    ty0 = project(0, B['top'], s0)[1]
    ty1 = project(0, B['top'], s1)[1]

    def top_in(px, py):
        s = (py - VP[1]) / B['top']
        return s0 <= s <= s1 and abs((px - VP[0]) / s) <= u + .4
    for (x, y), a in cover(top_in, 0, ty0 - 1, N - 1, ty1 + 1).items():
        s = (y + .5 - VP[1]) / B['top']
        uu = (x + .5 - VP[0]) / s
        fold = math.sin(uu / 3.1 + 1.2 * math.sin(s * 7) + .8) + .4 * math.sin(uu / 1.6 + s * 11 + 1)
        step = 4.6 + .6 * fold - .8 * (abs(uu) / u) ** 2 + 1.2 * (s - s0) / (s1 - s0)
        step += .5 * (vnoise(x * 1.7, y * 2.3, 1.6, 17) - .5)
        put(im, x, y, ramp('qc_icehotel_fur', step), a)
    # a second throw folded across the foot: a deeper band of fur with a lit fold along its top
    for y in range(int(ty1) - 1, int(ty1) + 1):
        s = (y + .5 - VP[1]) / B['top']
        for x in range(N):
            uu = (x + .5 - VP[0]) / s
            if abs(uu) <= u + .4:
                k = y - (int(ty1) - 1)
                step = (5.6 if k == 0 else 3.6) + .4 * math.sin(uu / 1.7) - .6 * (abs(uu) / u) ** 2
                put(im, x, y, ramp('qc_icehotel_fur', step))
    # the rail: pale birch, its top edge lit
    rx0, ry0 = project(-u, B['rail'], s1)
    rx1, ry1 = project(u, B['base'], s1)
    for y in range(int(ry0), int(math.ceil(ry1))):
        for x in range(int(rx0), int(math.ceil(rx1))):
            put(im, x, y, ramp('qc_icehotel_wood', 7.2 - 1.2 * (y - int(ry0)) / max(1, ry1 - ry0)
                                + (.8 if x == int(rx0) else 0)))
    # the fur hanging over the rail: one soft edge in long uneven swags, deepest left of the middle
    for x in range(int(rx0), int(math.ceil(rx1))):
        t = (x + .5 - rx0) / (rx1 - rx0)
        hang = .3 + .8 * math.sin(math.pi * t) + .45 * math.sin(x * .7 + 1)
        for j in range(max(1, int(hang + .5) + 1)):
            put(im, x, int(ry0) - 1 + j, ramp('qc_icehotel_fur', 4.4 - .4 * j))
    # two pillows at the head, plump, off-white with lilac shade
    for side in (-1, 1):
        cx, cy = project(side * u * .44 - .6, B['top'] - .9 + .25 * side, s0 + .06)
        for y in range(int(cy) - 3, int(cy) + 4):
            for x in range(int(cx) - 7, int(cx) + 8):
                d = (abs(x + .5 - cx) / 5.0) ** 3 + (abs(y + .5 - cy) / 2.1) ** 2.4
                if d < 1:
                    step = 8.0 - 2.4 * (y + .5 - cy + 2) / 4 + .6 * (side * (x + .5 - cx) < 0) - 1.4 * d * d
                    put(im, x, y, ramp('qc_icehotel_wool', step), min(1, (1 - d) * 4))


def table(im, art):
    """A small block of ice beside the bed: its top lit, its front glowing, its foot in shade."""
    T = TABLE
    x0, y0 = project(T['u0'], T['top'], T['s1'])
    x1, y1 = project(T['u1'], FLOOR, T['s1'])
    yb = project(T['u0'], T['top'], T['s0'])[1]
    for y in range(int(yb), int(y1) + 1):
        for x in range(int(round(x0)), int(round(x1))):
            if y < int(y0):
                put(im, x, y, ice(0, 8.4))
            else:
                t = (y - y0) / max(1, y1 - y0)
                put(im, x, y, ice(0, 6.4 - 2.8 * t + (1.0 if x == int(round(x0)) else 0)))


CANDLES = [(1, 4), (3, 3)]     # (x offset from the table's left, wax height): one taller


def candle_spots():
    T = TABLE
    x0, y0 = project(T['u0'], T['top'], T['s1'])
    return [(int(round(x0)) + dx, int(y0) - 1, h) for dx, h in CANDLES]


def flicker(b, i):
    """0..1, a candle's breath: slow, at most one rise and fall every five poses."""
    p = b / POSES
    return .5 + .3 * math.sin(2 * math.pi * (3 * p + .37 * i)) + .2 * math.sin(2 * math.pi * (5 * p + .61 * i + .2))


def candles(im, b):
    """Two candles in glass on the table, one taller: cream wax in a pale glass, and a soft flame."""
    for i, (x, foot, h) in enumerate(candle_spots()):
        for j in range(h):
            put(im, x, foot - j, ramp('qc_icehotel_wool', 8.8 - .2 * j))
        f = flicker(b, i)
        put(im, x, foot - h, ramp('qc_window', 7.6 + 1.4 * f))
        put(im, x, foot - h - 1, ramp('qc_window', 6.2 + 2.6 * f), .35 + .65 * f)


def warm_light(im, b):
    """The candles' light on what is near: each pixel raised toward honey and cream by its own brightness, breathing a
    little with the flames."""
    f = .5 * (flicker(b, 0) + flicker(b, 1))
    for y in range(N):
        for x in range(N):
            fade = still_fade(x, y, _ART[0])
            w = candle_warmth(x, y) * (.88 + .12 * (fade * f + (1 - fade) * .5))
            if w > .03:
                c = im[y, x]
                g = .299 * c[0] + .587 * c[1] + .114 * c[2]
                warm = arr(ramp('qc_lamp', min(10, 3.8 + g / 30)))
                im[y, x] = c + (warm - c) * .72 * w


# ---- the chandelier

def chandelier_shape(art):
    """The chandelier's pixels: {(x, y): (step, order)}. An ice chandelier seen a little from the side: a short stem
    of clear ice with two knobs (each two rows tall, so no knob makes a cross), and from its foot curved arms
    sweeping out and up to a ring, the back arms dim and higher, the front ones lit and lower. On each arm's end
    stands an upright prism, between the arms hang short drops, and a last drop hangs under the stem. order: a
    prism's place round the ring (0..1, from the front left round to the back) for the sparkle; -1 for the frame."""
    g = GEOM[art]
    cx, hub, ring, rx, ry, arms = g['chand']
    out = {}

    def put_px(x, y, step, order=-1.0, over=True):
        q = (int(math.floor(x)), int(math.floor(y)))
        if over or q not in out:
            out[q] = (step, order)
    # the arms, back ones first: from the stem's foot, a sag, then up to the ring
    ends = []
    for i in range(arms):
        a = 2 * math.pi * (i + .5) / arms
        ex, ey = cx + rx * math.cos(a), ring + ry * math.sin(a)
        front = math.sin(a)
        ends.append((front, a, ex, ey))
    ends.sort()
    order_of = lambda a: (((a - math.pi / 2) / (2 * math.pi)) + .5) % 1.0   # noqa: E731

    def arcs_and_arms(half):
        n = 120                                   # the ring through the arms' ends: back arc dim, front arc lit
        for j in range(n):
            a = 2 * math.pi * j / n
            if (math.sin(a) > 0) == (half > 0):
                put_px(cx + rx * math.cos(a), ring + ry * math.sin(a) + .5,
                       7.8 - .9 * math.cos(a) if half > 0 else 5.0)
        for front, a, ex, ey in ends:
            if (front > 0) != (half > 0):
                continue
            for j in range(41):
                t = j / 40
                x = cx + (ex - cx) * t
                y = hub + (ey - hub) * t + (2.0 if art else 1.0) * math.sin(math.pi * t) * (1 - t * .3)
                put_px(x, y + .5, (7.4 if front > 0 else 5.0) + 1.0 * (1 - t))
                if front > 0 and art and .15 < t < .85:
                    put_px(x, y + 1.5, 5.4, over=False)
    arcs_and_arms(-1)
    # the stem and its knobs
    top = g['chain'] + (7 if art else 2)
    for y in range(top, hub + 1):
        put_px(cx, y, 7.0 - .8 * ((y - top) % 3 == 2))
    for ky in ((top + 1, hub - 2) if art else ()):
        for dy in (0, 1):
            for dx in (-1, 1):
                put_px(cx + dx, ky + dy, 6.0 + .8 * (dx < 0) - .6 * dy)
    # inside the ring, the far prisms seen through the near ones: a bowl of soft light that hides the stem
    for y in range(int(ring - ry) - 1, int(ring + ry) + 2):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            e = ((x + .5 - cx) / rx) ** 2 + ((y + .5 - ring - .5) / ry) ** 2
            if e < 1.15:
                c = (x + .5 - cx) / rx
                put_px(x, y, 6.0 + 1.2 * noise(x, 3, 44) - .8 * c, .5 + .5 * c, over=e < .8)
    arcs_and_arms(1)
    # the prisms on the arms' ends, then the drops between them, the front ones last
    for front, a, ex, ey in ends:
        h = (3 if art else 2) if front > -.3 else (2 if art else 1)
        for j in range(h):
            put_px(ex, ey - j, (8.8 if front > 0 else 6.4) - .5 * j + (.8 if j == h - 1 else 0), order_of(a))
    for i in range(arms):
        a = 2 * math.pi * i / arms
        front = math.sin(a)
        x, y = cx + rx * .92 * math.cos(a), ring + ry * .92 * math.sin(a)
        ln = (2 if art else 1) + (1 if front > .3 and art else 0)
        for j in range(ln):
            put_px(x, y + 1 + j, (7.8 if front > 0 else 5.2) - .7 * j, order_of(a), over=front > 0)
    for j in range(3 if art else 1):
        put_px(cx, hub + 1 + j, 8.6 - 1.0 * j, .5)
    # close any hole inside the cluster: a pixel of the dark wall there would read as an eye
    for (x, y) in [(x, y) for x in range(N) for y in range(N) if (x, y) not in out]:
        if (x - 1, y) in out and (x + 1, y) in out and (x, y - 1) in out:
            out[(x, y)] = (6.4, out[(x - 1, y)][1])
    return out


def sparkle(b, order):
    """The sparkle running round the prisms once a loop, from about pose 7 to 24: 0..1 for a prism at `order`."""
    if order < 0:
        return 0.0
    centre = 7 + 15 * order
    return max(0.0, 1 - abs(b - centre) / 2.8)


def chandelier(im, art, b):
    g = GEOM[art]
    cx = g['chand'][0]
    top = g['chain'] + (7 if art else 2)
    for y in range(g['chain'], top):
        put(im, int(cx), y, ice(0, 6.6 if y % 2 else 5.0))
    for (x, y), (step, order) in chandelier_shape(art).items():
        lit = sparkle(b, order)
        put(im, x, y, ice(0, min(10, step + 1.1 + 2.6 * lit)))
        if lit > .4 and step > 6.0:
            put(im, x, y, '#FFFFFF', min(.9, (lit - .4) * 1.5))


def chandelier_glow(im, art):
    cx, hub, ring, rx, ry, arms = GEOM[art]['chand']
    cy = ring + 1
    r = 12.0 if art else 7.0
    for y in range(N):
        for x in range(N):
            d = math.hypot(x + .5 - cx, (y + .5 - cy) * 1.15) / r
            if d < 1 and still_fade(x, y, art) >= 1:
                put(im, x, y, '#7AA0F8', .28 * (1 - d) ** 2)


# ---- frost glints and the mist

def rib_point(s, th):
    """The point of the rib at depth s, at angle th round it: 0 the right springing, pi the left; below the
    springing (th < 0 or th > pi) it runs down the wall."""
    if th < 0:
        return project(HALF, SPRING - th * 12, s)
    if th > math.pi:
        return project(-HALF, SPRING + (th - math.pi) * 12, s)
    return project(HALF * math.cos(th), SPRING - RISE * math.sin(th), s)


# each glint: the rib's depth, the angle it starts at, the way it creeps, the pose it is brightest
GLINTS = {
    True: [(1.19, 2.3, -1, 5), (1.42, .3, 1, 13), (1.0, 2.0, 1, 20), (1.42, 3.6, -1, 27), (1.19, -.7, 1, 1)],
    False: [(1.42, -.4, 1, 6), (1.42, 3.9, -1, 15), (1.19, -1.0, 1, 23), (1.19, 4.0, -1, 30)],
}


def on_ice(x, y, art):
    """Whether (x, y) shows a rib's ice, not the door, the niche or the snow."""
    if not (0 <= x < N and 0 <= y < N) or (x, y) in door_cells() or (x, y) in niche_cells():
        return False
    return room(art)[(x, y)][0] == 'ice' and hits()[(x, y)][0] != 'end'


def glints(im, art, b):
    """A few frost glints creeping along the ice ribs, one or two at a time: each a soft point of light that comes
    up, travels a few pixels and fades, so a pixel it passes brightens once and dims once a loop."""
    for s, th0, way, peak in GLINTS[art]:
        d = (b - peak + POSES / 2) % POSES - POSES / 2          # poses from its brightest, round the loop
        if abs(d) > 6:
            continue
        env = .5 + .5 * math.cos(math.pi * d / 6)
        r = HALF * s if th0 > 0 and th0 < math.pi else 12 * s
        th = th0 + way * (d + 6) * .32 / max(r, 1)
        gx, gy = rib_point(s, th)
        for y in range(int(gy) - 2, int(gy) + 3):
            for x in range(int(gx) - 2, int(gx) + 3):
                a = env * math.exp(-((x + .5 - gx) ** 2 + (y + .5 - gy) ** 2) / .9)
                if a > .04 and on_ice(x, y, art) and still_fade(x, y, art) >= 1:
                    put(im, x, y, '#F4FAFF', .85 * a)


def mist(im, art, b):
    """A wisp of mist drifting in at the doorway's foot over the floor, thinning as it comes, from pose 12 to 30."""
    cells = door_cells()
    if not cells:
        return
    x0 = min(x for x, _ in cells)
    foot = max(y for _, y in cells)
    for y in range(foot - 7, min(N, foot + 3)):
        for x in range(x0, x0 + 24):
            depth = (x - x0) / 24
            band = math.exp(-((y + .5 - (foot - 2 - 2.5 * depth - .8 * math.sin(x * .45))) / 1.6) ** 2)
            band = math.exp(-((y + .5 - (foot - 2 - 2.5 * depth - .8 * math.sin(x * .45))) / 2.2) ** 2)
            body = band * (1 - depth) ** 1.1 * (.6 + .4 * vnoise(x, y * 2, 3, 29))
            ph = 12 + 10 * depth + 2 * vnoise(x, y, 4, 31)
            t = (b - ph) / 9.0
            if 0 < t < 1 and still_fade(x, y, art) >= 1:
                put(im, x, y, '#E4E6FA', .75 * body * math.sin(math.pi * t) ** 2)


# ---- a frame

def frame(k, art):
    use(art)
    b = beat(k)
    im = np.zeros((N, N, 3))
    shell(im, art, b)
    door(im, art)
    niche(im, art)
    chandelier_glow(im, art)
    bed(im, art)
    table(im, art)
    warm_light(im, b)
    candles(im, b)
    chandelier(im, art, b)
    glints(im, art, b)
    mist(im, art, b)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'icelight')


def look(keys=(0, 12, 18, 24)):
    """A quick look without the build: the frames at 8x and the panel at 1x and 2x."""
    from PIL import Image
    out = os.path.join(os.environ.get('PIXOO_DESIGNS', '.'), SLUG)
    os.makedirs(out, exist_ok=True)
    sheet = Image.new('RGB', (len(keys) * 520, 2 * 520), (30, 30, 30))
    small = Image.new('RGB', (len(keys) * 200, 2 * 136), (24, 24, 24))
    for j, art in enumerate((False, True)):
        for i, k in enumerate(keys):
            im = Image.fromarray(np.clip(frame(k, art), 0, 255).astype('uint8'))
            sheet.paste(im.resize((512, 512), Image.NEAREST), (i * 520, j * 520))
            small.paste(im, (i * 200, j * 136))
            small.paste(im.resize((128, 128), Image.NEAREST), (i * 200 + 68, j * 136))
    sheet.save(os.path.join(out, 'look.png'))
    small.save(os.path.join(out, 'look-small.png'))


if __name__ == '__main__':
    if '--look' in sys.argv:
        look()
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'vault': [(0, '#0C1450'), (27, '#0C1450')]})
    pk.finish(problems, code)
