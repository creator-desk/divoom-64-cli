"""mont-saint-michel: Mont-Saint-Michel, a design of Islands (gallery 2027-08-07).

The picture. A summer evening at high tide in the bay of Mont-Saint-Michel. The island rises alone out of a
mirror of silver-gold water, a pointed pyramid: at the bottom the grey ramparts with their round towers and the
gate; above them the village's steep slate roofs and pale stone houses stacked up the slope, with a few trees and
the woods on the steep north side; above that the abbey's long walls and buttresses, the tall buttressed wall of
the north side in shade; and on top the church, its square tower and a tall, slender spire with a plain gold tip.
The sun is low on the right: the stone is warm honey on the lit side and blue-grey on the shadow side, under a pale
gold sky. A long low causeway runs out to the gate, just awash, with a few tiny people walking it. Far off, a flat
shore with a line of poplars. The island's reflection fills the bay below it.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on one shared beat: of every three frames two may change
and the third holds (`pose`). Frame 0: the island and its unbroken reflection, the spire's gold tip in the light, a
gull standing on a rampart tower. The gull takes off and climbs to the spire's tip, flaps over it, slips off, circles
out and back, tries again, misses again, and glides down to its tower, where it smooths its feathers as if that was
the plan. Meanwhile slow broad ripples lap over the causeway, the reflection wavers and settles, two more gulls wheel
over the ramparts, the walkers on the causeway reach the gate (they are three on one circuit whose two ends, the
gate and the near edge, are out of sight), and the light on the stone warms a step and eases back.

How it is drawn. The island is built in its own coordinates (u: columns from the spire's axis, h: rows above the
water) from hand-placed parts: the rock, the woods, the abbey's blocks, the church, the village's houses and the
ramparts, each pixel a material and a step on that material's ramp, and laid on the panel mirrored (x = ax - u),
so the village's slope runs down to the right. The light comes from the right: each block's sunny edge lit, its
far edge in shade, the village's flank warm and the north side cool. Thin streaks of cloud lie still in the sky.

The face. The island stands lower and to the left, its church on row 26 and its tower and spire in the left-hand
column, so the sky behind the clock and the date is still, and the causeway runs out across the open bay to the
right. The gull's flight keeps to that column above row 28 (it leaves the panel at the edge when it circles), and
the evening warmth fades out over 4 px before the clock's space.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise, stops_colour  # noqa: E402

SLUG = 'mont-saint-michel'
POSES = 32
META = {"title": "Mont-Saint-Michel", "category": "nature",
        "description": "The abbey island rises from a shining bay at high tide on a summer evening, walkers cross "
                       "the causeway and a gull keeps missing the tip of the spire. #montsaintmichel #normandy "
                       "#pixelart"}
TEXT = pk.TEXT

pk.register_ramps({
    # granite and dressed stone: blue-grey in shade, warm honey in the evening sun
    'is_msm_stone': pk.make_ramp(['#262A4A', '#3E4470', '#62668E', '#90849E', '#C8967E', '#EAB078', '#FCD096']),
    # the village's pale houses: a little lighter and creamier than the abbey's granite
    'is_msm_house': pk.make_ramp(['#363A5C', '#5E6488', '#9A90A6', '#D4A88E', '#F0C696', '#FCE0B4']),
    # slate roofs: deep blue-grey, a pale lilac sheen where the sun grazes them
    'is_msm_slate': pk.make_ramp(['#181C34', '#2A3050', '#40486C', '#606A8C', '#8E94AE', '#BCB8C4']),
    # the rock itself: warmer and browner than the walls
    'is_msm_rock': pk.make_ramp(['#24223A', '#423A54', '#6A5864', '#9A7666', '#C89A74', '#E8C08A']),
    # trees on the rock
    'is_msm_leaf': pk.make_ramp(['#142828', '#22403A', '#36583E', '#587A46', '#8EA05A', '#C4C27A']),
})

SKY = [(0, '#AEC2E2'), (10, '#C6D0E2'), (20, '#E2DCD8'), (30, '#F6E2C4'), (38, '#FFE2AE'), (46, '#FFD898'),
       (63, '#FFD898')]
GLOW = (70, 40, 34, '#FFF2C8')                    # the low sun's glow, off the panel at the right
GOLD = ['#FFF8D0', '#FFDE6A', '#D8A030', '#8A5E22']
SPIRE = ['#454A6C', '#5E6282', '#33385A']          # spire: lit side, catch-light, shade


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def put(f, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        f[(x, y)] = c


# ---- layout of each version: the spire's column, the island's waterline, the far shore's row

LAYOUT = {False: dict(ax=6, wl=52, hz=45), True: dict(ax=29, wl=51, hz=45)}


# ---- the island, in its own coordinates: u columns from the spire's axis, h rows above the water (1 = lowest)

def side(u):
    """How much a column faces the evening sun: 1 on the left flank, 0 on the right."""
    return max(0.0, min(1.0, 0.55 - u / 22.0))


def rock_top(u):
    if u <= 0:
        t = 23.0 + u * 0.78
    else:
        t = 23.0 - u * 1.15
    return t + 1.2 * (vnoise(u, 0, 3.0, 7) - 0.5)


class Island:
    """{(u, h): (material, step, warmth)}: painted back to front; warmth is how much the evening light lifts it."""

    def __init__(self):
        self.px = {}

    def set(self, u, h, mat, step, warm=0.0):
        self.px[(u, h)] = (mat, step, warm)

    def wall(self, u0, u1, h0, h1, mat='stone', bright=0.0, edges=True):
        """A wall facing us, warmer on the island's sunny flank; with edges, the column towards the sun lit and
        the far one in shade."""
        for u in range(u0, u1 + 1):
            for h in range(h0, h1 + 1):
                s = 2.8 + 3.8 * side(u) + bright + 0.4 * (vnoise(u, h, 2.0, 11) - 0.5)
                if edges and u == u0:
                    s += 1.5
                elif edges and u == u1 and u1 > u0 + 1:
                    s -= 1.6
                self.set(u, h, mat, s, 1.0 if u < u1 else 0.3)

    def slits(self, us, hs):
        for u in us:
            for h in hs:
                self.set(u, h, 'slate', 0.2)

    def roof(self, u0, u1, h0, h1, inset=1, sheen=0.0):
        """A slate roof seen from the side, rows h0..h1, each row `inset` narrower at both ends; its top row
        catches a lilac sheen."""
        for i, h in enumerate(range(h0, h1 + 1)):
            a, b = u0 + i * inset, u1 - i * inset
            for u in range(a, b + 1):
                s = 3.0 + 1.6 * side(u) + sheen + (1.6 if h == h1 else 0.0)
                if u == a:
                    s += 0.8
                elif u == b:
                    s -= 0.8
                self.set(u, h, 'slate', s, 0.4)

    def gable(self, u0, w, hb, hw, mat='house', bright=0.0, win=True):
        """A house with its gable to us: walls hw rows from hb, a steep slate gable over them, lit on its left
        slope."""
        u1 = u0 + w - 1
        self.wall(u0, u1, hb, hb + hw - 1, mat, bright + 0.8, False)
        if win:
            self.set(u0 + (w - 1) // 2, hb + hw - 2 if hw > 1 else hb, 'slate', 0.8)
        top = hb + hw
        for i in range((w + 1) // 2):
            a, b = u0 + i, u1 - i
            for u in range(a, b + 1):
                lit = u <= (u0 + u1) / 2.0 - 0.5 or a == b
                s = (3.0 if lit else 1.2) + 1.2 * side(u) + (1.0 if u == a and lit else 0.0)
                self.set(u, top + i, 'slate', s, 0.5 if lit else 0.1)

    def side_house(self, u0, w, hb, hw, mat='house', bright=0.0):
        """A house side-on: walls, then a slate roof two rows high whose ridge runs along it."""
        u1 = u0 + w - 1
        self.wall(u0, u1, hb, hb + hw - 1, mat, bright + 0.8, False)
        if w >= 4:
            self.set(u0 + 2, hb + hw - 1, 'slate', 0.8)
        self.roof(u0, u1, hb + hw, hb + hw + 1, 1, -0.6)

    def tree(self, cu, ch, r):
        """A round clump of leaves with a ragged edge, lit on its top and its sunny side."""
        for u in range(int(cu - r - 2), int(cu + r + 3)):
            for h in range(int(ch - r - 2), int(ch + r + 3)):
                d = math.hypot((u - cu) / r, (h - ch) / (r * 0.9))
                if d <= 1.0 + 0.6 * (vnoise(u, h, 1.4, 19) - 0.5):
                    lit = 0.5 + 0.35 * (cu - u) / r + 0.45 * (h - ch) / r
                    self.set(u, h, 'leaf', 1.4 + 3.6 * max(0.0, min(1.0, lit)) + 0.8 * side(u), 0.4)


    def tower(self, cu, r, top):
        """A round rampart tower standing out of the wall: a bright column towards the sun, one shaded column on
        its far side, a dark band of machicolations under its parapet."""
        for u in range(cu - r, cu + r + 1):
            for h in range(1, top + 1):
                s = 4.6 + 2.6 * side(u)
                if u == cu - r:
                    s += 1.2
                elif u == cu + r:
                    s -= 1.8
                if h == top - 1:
                    s -= 1.8
                if h == 1:
                    s -= 1.4
                self.set(u, h, 'stone', s, 0.8)


def build_island():
    I = Island()
    # the rock under everything: a pointed hill, gentler on the village's side
    for u in range(-29, 21):
        t = rock_top(u)
        for h in range(1, int(t) + 1):
            g = vnoise(u, h, 2.6, 23)
            s = 1.8 + 4.0 * side(u) + 1.6 * (g - 0.5) + 0.8 * ((h + u) % 3 == 0) * (g > 0.6)
            I.set(u, h, 'rock', s, 0.8 * side(u))
    # the abbey: the block under the church, the great buttressed wall on the north side, the lodgings
    I.wall(-4, 2, 14, 21, 'stone')
    I.wall(3, 9, 11, 21, 'stone', -0.4)
    for u in (3, 5, 7, 9):                        # the buttresses' edges
        for h in range(11, 22):
            I.set(u, h, 'stone', 4.2 - 0.3 * (u - 3) + 0.4 * (h > 16), 0.6)
    for u in (4, 6, 8):
        I.set(u, 21, 'stone', 1.6, 0.2)
    I.slits((4, 6, 8), (16, 17, 18))
    I.roof(3, 9, 22, 22, 0, -0.4)
    I.wall(-11, -5, 15, 19, 'stone', 0.3)
    I.slits((-8,), (16, 17))
    I.wall(-12, -10, 20, 21, 'stone', 0.5)
    I.roof(-9, -5, 20, 21, 0)
    # the church: nave walls with tall windows, the roof, the choir at its east end
    I.wall(-9, 5, 22, 23, 'stone', 0.4)
    I.slits((-6, -3, 3), (22, 23))
    I.roof(-9, 5, 24, 26, 1, 0.6)
    I.wall(6, 8, 22, 24, 'stone', -0.2)
    I.roof(6, 8, 25, 25, 0)
    # the crossing tower
    for u in range(-2, 3):
        for h in range(27, 32):
            s = (8.0, 7.2, 5.0, 3.2, 2.6)[u + 2] - (1.2 if h == 31 else 0.0)
            I.set(u, h, 'stone', s, 1.0 if u <= 0 else 0.3)
    I.slits((-1,), (28, 29, 30))                  # one tall belfry opening on the lit face
    # the woods on the steep north side, over the foot of the great wall
    for (cu, ch, r) in ((9.5, 13.5, 1.7), (11.5, 10, 2.2), (14.5, 6.5, 2.3), (17, 3, 1.9), (8, 10, 1.6),
                        (12, 4, 1.8), (7, 13, 1.3)):
        I.tree(cu, ch, r)
    # the village: houses stacked up the other flank, back rows first, among a few trees
    I.gable(-12, 4, 14, 2, 'house', 0.2)
    I.tree(-14.5, 15, 1.3)
    I.gable(-18, 5, 11, 2, 'house', 0.3)
    I.side_house(-13, 4, 11, 2, 'stone', 0.4)
    I.tree(-7.5, 12.5, 1.4)
    I.side_house(-23, 5, 8, 2)
    I.gable(-18, 4, 8, 2, 'stone', 0.4)
    I.gable(-11, 5, 8, 3, 'house')
    I.tree(-4.5, 9.5, 1.3)
    I.side_house(-27, 4, 4, 2, 'house', 0.3)
    I.gable(-23, 5, 4, 3, 'stone', 0.5)
    I.side_house(-17, 4, 4, 2)
    I.gable(-12, 4, 4, 3, 'house', 0.3)
    I.side_house(-7, 5, 5, 2, 'stone', 0.5)
    I.gable(-1, 4, 4, 3, 'house', -0.3)
    # the ramparts along the water, the gate and the round towers
    for u in range(-29, 21):
        for h in range(1, 4):
            s = 4.4 + 2.6 * side(u) + (1.2 if h == 3 else 0.0) - (1.6 if h == 1 else 0.0)
            I.set(u, h, 'stone', s, 0.8)
    for (cu, r, top) in ((-26, 1, 4), (-19, 2, 5), (-3, 1, 4), (3, 2, 5), (10, 1, 4), (17, 1, 4)):
        I.tower(cu, r, top)
    I.tower(-10, 2, 6)                            # the gate's tall tower
    for (u, h) in ((-14, 1), (-13, 1), (-14, 2), (-13, 2)):
        I.set(u, h, 'slate', 0.0)                 # the gate's dark arch
    return I


ISLAND = build_island()
RAMPS = {'stone': 'is_msm_stone', 'house': 'is_msm_house', 'slate': 'is_msm_slate', 'rock': 'is_msm_rock',
         'leaf': 'is_msm_leaf'}


def spire_pixels():
    """{(u, h): colour} of the spire over the tower: a wider foot with corner pinnacles, then a 1 px needle, a plain
    gold tip."""
    out = {}
    for h in (32, 33):
        for u in (-1, 0, 1):
            out[(u, h)] = SPIRE[1] if u < 0 else SPIRE[0] if u == 0 else SPIRE[2]
    out[(-2, 32)] = SPIRE[1]
    out[(2, 32)] = SPIRE[2]
    for h in (34, 35):
        out[(-1, h)] = SPIRE[1]
        out[(0, h)] = SPIRE[2]
    for h in range(36, 41):
        out[(0, h)] = SPIRE[0]
    out[(0, 41)] = GOLD[2]
    out[(0, 42)] = GOLD[1]
    out[(0, 43)] = GOLD[0]
    return out


SPIRE_PX = spire_pixels()


def island_colours(warm, reach=lambda u, h: 1.0):
    """{(u, h): colour} with the evening light lifted by `warm` (0..1), as far as reach(u, h) lets it."""
    out = {}
    for q, (mat, step, w) in ISLAND.px.items():
        out[q] = shade(RAMPS[mat], step + 0.9 * warm * w * reach(*q))
    out.update(SPIRE_PX)
    return out


def calm_fade(x, y):
    """On the face, how much a pixel may change: nothing beside the clock (paint_kit.near_calm), faded in over 4 px."""
    d = max(10 - x, x - 54, y - 27)
    return max(0.0, min(1.0, (d - 1) / 4.0))


# ---- sky, shore and water

# long thin streaks of evening cloud, lit rose-gold from below: (middle column, row, half length, colour)
CLOUDS = [(14, 12, 11, '#E4CCD4'), (47, 7, 9, '#D6CADC'), (50, 30, 13, '#F8D2BC'), (16, 33, 8, '#F6D4C0'),
          (36, 37, 7, '#FCDCC0')]


def sky(x, y):
    c = pk.sky_at(SKY, x, y, GLOW)
    for (cx, cy, hl, col) in CLOUDS:
        d = abs(x + 0.5 - cx) / hl
        if d < 1:
            a = smoothstep((1 - d) * 2.2) * (0.85 if y == cy else 0.35 if y == cy + 1 and d < 0.7 else 0)
            a *= 0.6 + 0.4 * vnoise(x, y, 3.0, cy)
            if a > 0:
                c = mix(c, col, a)
    return c


def shore(art):
    """{(x, y): colour} of the far flat shore on the horizon row hz - 1 and its lines of poplars."""
    hz = LAYOUT[art]['hz']
    out = {}
    for x in range(N):
        out[(x, hz - 1)] = mix('#8C8AA0', '#A69C9E', vnoise(x, 0, 4.0, 3))
    rows = ((0, 4), (8, 12), (54, 63)) if art else ((34, 38), (42, 53), (58, 63))
    for (a, b) in rows:
        for x in range(a, b + 1):
            tall = 1 + int(2.8 * noise(x, 2, 13) * min(1.0, 0.5 + 0.5 * min(x - a, b - x)))
            for j in range(tall):
                out[(x, hz - 2 - j)] = '#687680' if j < tall - 1 else '#7A8690'
    return out


# ---- the causeway: from the gate out to the near left

def causeway_path(art):
    L = LAYOUT[art]
    gx, wl = L['ax'] + 13.5, L['wl']
    return (gx, wl + 0.5), (gx + 27, wl + 14.5)


def causeway(art):
    """{(x, y): (colour, s)}: the causeway's top, s its place along it (0 at the gate, 1 at the far end)."""
    (x0, y0), (x1, y1) = causeway_path(art)
    out = {}
    for i in range(200):
        s = i / 199
        x, y = x0 + (x1 - x0) * s, y0 + (y1 - y0) * s
        w = 0.5 + 1.2 * s
        for xx in range(int(x - w), int(x + w) + 1):
            q = (xx, int(y))
            if 0 <= q[0] < N and 0 <= q[1] < N and q not in out:
                out[q] = s
    return out


def open_water(x, y, hz):
    """The open bay at (x, y): the sky mirrored about the horizon, a little silvered, cooler nearer us."""
    jj = y - hz
    c = mix(sky(x, max(0, hz - 1 - 2 * jj)), '#E2DCD2', 0.22)
    return mix(c, '#AEB6CC', 0.3 * min(1.0, jj / 20.0))


def bars(art):
    """{(x, y): strength} of still dashes of ripple on the water, short and close far off, longer near us."""
    L = LAYOUT[art]
    out = {}
    for y in range(L['hz'] + 1, N):
        d = (y - L['hz']) / (N - L['hz'])
        x = int(noise(y, 1, 71) * 6)
        while x < N:
            ln = 2 + int((2 + 5 * d) * noise(x, y, 72))
            if noise(x, y, 73) < 0.35 + 0.2 * d:
                for i in range(x, min(N, x + ln)):
                    out[(i, y)] = 0.7 + 0.3 * noise(i, y, 74)
            x += ln + 2 + int(6 * noise(x, y, 75))
    return out


BARS = {art: bars(art) for art in (False, True)}


# ---- a frame

def env(t, a, b):
    """0 outside a..b of the loop, rising and falling once inside it."""
    if not a <= t <= b:
        return 0.0
    return 0.5 - 0.5 * math.cos(2 * math.pi * (t - a) / (b - a))


def frame(k, art):
    p = pose(k)
    t = p / POSES
    L = LAYOUT[art]
    ax, wl, hz = L['ax'], L['wl'], L['hz']
    warm = round(4 * env(t, 0.25, 0.85)) / 4
    isl = island_colours(warm, (lambda u, h: 1.0) if art else (lambda u, h: calm_fade(ax - u, wl - h)))
    f = {}
    for y in range(hz):
        for x in range(N):
            f[(x, y)] = sky(x, y)
    sh = shore(art)
    f.update(sh)
    # island pixels on the panel
    ipx = {}
    for (u, h), c in isl.items():
        x, y = ax - u, wl - h
        if 0 <= x < N and 0 <= y < N:
            ipx[(x, y)] = c
    # water: the island's reflection about wl, the shore's about hz, else the sky's; still dashes of ripple over it
    rip = env(t, 0.1, 0.9)
    bars = BARS[art]
    for y in range(hz, N):
        for x in range(N):
            j = y - wl
            c = None
            open_c = open_water(x, y, hz)
            if j >= 0:
                dx = 0.8 * rip * math.sin(2 * math.pi * (t * 2 - j / 6.0))
                sx = x + dx
                x0 = math.floor(sx)
                a = ipx.get((x0, wl - 1 - j))
                b = ipx.get((x0 + 1, wl - 1 - j))
                if a or b:
                    c = mix(a or b, b or a, sx - x0)
                    c = mix(c, '#2E3662', 0.6 + 0.008 * j)
                    if j == 0:
                        c = mix(c, '#E8E4E0', 0.55)
            if c is None:
                jj = y - hz
                sc = sh.get((x, hz - 1 - jj))
                c = mix(sc, '#7C86A0', 0.3) if sc else open_c
                inside = False
            else:
                inside = True
            w = bars.get((x, y))
            if w:
                if inside:
                    c = mix(c, open_c, w * (0.15 + 0.55 * rip))
                else:
                    c = mix(c, '#8E96B4', w * (0.10 + 0.22 * rip))
            band = math.sin(2 * math.pi * ((y - hz) / 9.0 - t))
            c = mix(c, '#FFF6E0', 0.05 * max(0.0, band))
            f[(x, y)] = c
    f.update({q: c for q, c in ipx.items() if q[1] < wl})
    # the causeway, awash: a slow broad wave runs along it towards the gate
    cw = causeway(art)
    for (x, y), s in cw.items():
        if y < wl:
            continue
        wet = env((s + t) % 1.0, 0.0, 0.5)
        c = mix('#C8B4A0', '#E6D6C0', 0.5 + 0.5 * side(-10))
        f[(x, y)] = mix(c, mix(f[(x, y)], '#FFF8EC', 0.3), 0.75 * wet)
        if (x, y + 1) not in cw and y + 1 < N:
            f[(x, y + 1)] = mix(f[(x, y + 1)], '#6A6E88', 0.45)
    walkers(f, p, art)
    for i in range(2):
        wheeling(f, p, art, i)
    story_gull(f, p, art)
    return f


# ---- the walkers: three on one circuit from the near end of the causeway to the gate, both ends out of sight

WALKERS = [('#3A2A28', '#D84A4A'), ('#5A3A26', '#3E6CC4'), ('#2E2630', '#F0C24A')]
LEGS = '#2A2A40'


def walkers(f, p, art):
    (x0, y0), (x1, y1) = causeway_path(art)
    for i, (hair, top) in enumerate(WALKERS):
        s = (i / 3 + 0.08 - p / POSES / 3) % 1.0
        if s < 0.04:
            continue                                    # in through the gate
        x, y = int(round(x0 + (x1 - x0) * s)), int(math.floor(y0 + (y1 - y0) * s))
        if not (0 <= x < N and y < N + 2):
            continue
        for dy, c in ((-3, hair), (-2, top), (-1, LEGS)):
            put(f, x, y + dy, c)


# ---- gulls

GULL = {'w': '#FFFFFF', 'W': '#D2D6E4', 'g': '#8A90AE', 'k': '#2A2C3E', 'y': '#F4C040', 'o': '#E88A6A'}
# heading right; flipped for heading left
POSE = {
    'stand': ["....wy.",
              "kggwww.",
              ".kgWWW.",
              "...o.o."],
    'preen': ["..yw...",
              "kgwww..",
              ".kgWWW.",
              "...o.o."],
    'up':    ["k.....k",
              ".g...g.",
              "..wwwy.",
              "...W..."],
    'level': [".......",
              "kggwggk",
              "..WwWy.",
              "......."],
    'down':  [".......",
              ".gwwwy.",
              "k.....k",
              "......."],
    'reach': [".......",
              "kg.w.gk",
              "..wwy..",
              "..o.o.."],
    'brake': ["k...k..",
              ".g.g...",
              "..www..",
              "..oWWy."],
}
SMALL = {'glide': ["kg.gk", "..w.."], 'flap': ["..w..", "kg.gk"]}


def draw_gull(f, cx, cy, what, head, keep):
    rows = POSE[what]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in GULL:
                x = cx - 3 + (i if head > 0 else 6 - i)
                y = cy - 2 + j
                if keep(x, y):
                    put(f, x, y, GULL[ch])


# The gull's story, pose by pose: (u, h) of its middle in the island's coordinates, what it does, which way it
# heads (+1 towards the spire's side of the panel, -1 away). It stands on the tower at u 3, climbs to the tip,
# flaps over it and slips off, circles out and back, misses again, glides home and smooths its feathers.
STORY = [((3, 7.5), 'stand', -1), ((3, 7.5), 'stand', -1), ((3, 7.5), 'stand', 1), ((3, 9), 'up', 1),
         ((4, 12), 'down', 1), ((5, 16), 'up', 1), ((6, 21), 'down', 1), ((6, 27), 'up', 1),
         ((6, 33), 'down', 1), ((7, 40), 'up', 1), ((4, 49), 'down', 1), ((1, 47), 'up', 1),
         ((0, 47), 'reach', 1), ((4, 46), 'up', -1), ((6, 43), 'down', -1), ((9, 42), 'up', -1),
         ((9, 44), 'down', 1), ((5, 46), 'up', 1), ((1, 47), 'up', 1), ((0, 47), 'reach', 1),
         ((0, 47), 'up', 1), ((8, 42), 'level', -1), ((9, 36), 'level', -1), ((8, 29), 'level', -1),
         ((6, 22), 'level', -1), ((4, 15), 'down', -1), ((3, 10), 'brake', -1), ((3, 7.5), 'stand', -1),
         ((3, 7.5), 'preen', -1), ((3, 7.5), 'preen', -1), ((3, 7.5), 'stand', -1), ((3, 7.5), 'stand', -1)]


def story_gull(f, p, art):
    L = LAYOUT[art]
    (u, h), what, head = STORY[p]
    cx, cy = int(round(L['ax'] - u)), int(round(L['wl'] - h))
    keep = (lambda x, y: True) if art else (lambda x, y: not pk.near_calm(x, y))
    draw_gull(f, cx, cy, what, head, keep)


def wheeling(f, p, art, i):
    """Two small gulls wheeling slowly over the ramparts, once round a loop each, on opposite sides."""
    L = LAYOUT[art]
    a = 2 * math.pi * (p / POSES + 0.5 * i)
    cx = L['ax'] - (-13 if art else -16) + (11 if art else 9) * math.cos(a) * (1 if i == 0 else -1)
    cy = L['wl'] - (10 if i == 0 else 13) + 2.6 * math.sin(a)
    rows = SMALL['flap' if (p + 5 * i) % 8 in (0, 1) else 'glide']
    for j, row in enumerate(rows):
        for k, ch in enumerate(row):
            if ch in GULL:
                put(f, int(round(cx)) - 2 + k, int(round(cy)) + j, GULL[ch])


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'bay')


KEYS = [0, 9, 15, 21, 27, 33, 39, 45]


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


KEEP = [stops_colour(SKY, y) for y in range(28)]

if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'evening sky': SKY}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
