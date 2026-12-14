"""atchafalaya-houseboat: Atchafalaya, a design of the Louisiana series.

The picture. Sunset over a wide, still swamp lake in the Atchafalaya Basin. A small weathered houseboat is moored in
open water among bald cypress trees: a low wooden cabin in faded teal boards with a rust-streaked tin roof and a short
stovepipe, one warm lit window and a plain door, on a flat pontoon of dark planks. At its sunward end an open porch
with a level rail, a chair against the wall and a lantern hanging from the eave; a pirogue lies tied alongside in
front of it. Two big cypresses stand in the water at the panel's edges, their swollen buttressed trunks rising out of
their own reflections, their knees poking up around them, their flat feathery crowns black against the sky, long grey
beards of Spanish moss hanging from their limbs; two smaller ones stand further out, one by the boat. Far off, the
low dark line of the far shore's trees, and the sun half sunk behind it. The sky runs from soft violet overhead
through rose and coral to a blazing gold at the horizon, and the glassy water holds all of it, the sun's broken path
and the trees' and the houseboat's reflections. No sign, name, flag or lettering.

Something alive. A great blue heron stands on the porch rail, seen in profile, small and whole. It stretches its
neck, crouches and lifts off in slow wingbeats, glides low over the sunlit water toward the left, leaving a faint
wake, and is gone behind the near cypress. A fish rises and its rings spread. A breath of air sways the moss and
lets it settle, the reflections quiver, and the sky deepens a little. The heron glides back in from the right over
the cabin's roof, flares and lands on the rail again.

The story, once a loop (48 frames at 200 ms), told in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds. Frame 0: the heron on the rail, the water still. Poses 4-6 it stretches,
7 it crouches, 8 it lifts off, 9-14 it flies out (a downstroke, an upstroke, then a glide low over the water with a
wake) and passes behind the left cypress; 16-27 the fish rises and its rings spread, the moss sways, the heron comes
back from behind the right cypress gliding; 28-29 it flares and lands, 30 it settles, and 31 it stands on the rail again.

How it is drawn. Every thing is a layer of colour and coverage, painted back to front: the sky, the far shore and the
sun, the water (the sky mirrored and mixed toward a fixed rose, lilac and violet ramp), then each cypress and the
houseboat with its reflection mirrored at its own waterline, squashed for the cabin, swayed in pairs of rows by whole
pixels, and mixed toward the deep water. The cypresses are trunks that taper upward and flare at the foot in fluted
buttresses, with flat crowns made of ragged level tufts; moss hangs in tapering clumps of unlike length from the
tufts' undersides, a mid grey-olive darker than the sky. The heron is a set of hand-drawn sprites (standing,
stretching, crouching, lifting off, wings up, level and down, gliding, flaring), mirrored for direction and never
rotated, laid at whole pixels.

The face. The clock and the date sit on the still, pale rose-gold sky in the series' ink navy and plum. The crowns
and their moss stay in the side columns; between x 10 and 54 the far shore, the sun, the smaller cypresses and the
heron's whole flight stay below row 28, and the sky there never changes. The art version spreads the crowns further
across the top, lifts the smaller cypresses, lays a few long gold-lit clouds across the sky and lets the whole sky
deepen.

Ramps: the series' la_ shared ramps (from french_quarter_rain.py), and this design's la_atcha_teal (the cabin's
boards), la_atcha_tin (the roof), la_atcha_wood (the pontoon, deck, door and pirogue), la_atcha_heron, la_atcha_moss
and la_atcha_water (the sunset mirrored in the swamp).
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'atchafalaya-houseboat'
FRAMES, SPEED = 48, 200
META = {"title": "Atchafalaya", "category": "nature",
        "description": "A weathered houseboat moored among bald cypress and Spanish moss in the Atchafalaya Basin at "
                       "sunset, a great blue heron lifting off its porch rail over the still water. "
                       "#louisiana #swamp #pixelart"}
TEXT = pk.TEXT

# ---- the Louisiana series' light (shared, from french_quarter_rain.py)

pk.register_ramps({
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_dusk': pk.make_ramp(['#160F36', '#2E1C5A', '#58307A', '#8E4A88', '#C86C88', '#F09A80', '#FFC88C']),
    'la_cypress': pk.make_ramp(['#0C1A1A', '#183226', '#2C4C30', '#4E6C38', '#869A4C', '#C4C47C']),
    'la_river': pk.make_ramp(['#1E1418', '#3A2620', '#5E4030', '#8A6444', '#B8905E', '#E2C48C']),
    'la_carnival_purple': pk.make_ramp(['#1E0C34', '#3C1460', '#62228E', '#8A44B4', '#B880D8', '#E4C4F0']),
    'la_carnival_green': pk.make_ramp(['#082418', '#0E4426', '#1A6A34', '#3A9444', '#7CC064', '#C8E8A0']),
    'la_carnival_gold': pk.make_ramp(['#3C2010', '#7A4818', '#BC7E1E', '#E8B430', '#FFDC6A', '#FFF4C0']),
    'la_iron': pk.make_ramp(['#08080E', '#10141C', '#1A2028', '#283038', '#3E4648', '#5C6260']),
    'la_wet': pk.make_ramp(['#0E0C24', '#1A1838', '#2A2850', '#3E3C66', '#5E5A84', '#8E88A8']),
    'la_window': pk.make_ramp(['#4A1E3E', '#93364A', '#D8683E', '#FFA848', '#FFD478', '#FFF4C4']),
    'la_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
})

# ---- this design's own

pk.register_ramps({
    # the cabin's boards: faded teal, violet-blue in the shade, a warm sage where the sunset catches them
    'la_atcha_teal': pk.make_ramp(['#182238', '#284250', '#40646A', '#6A8C84', '#A0B49C', '#DCD6B6']),
    # the tin roof: violet-grey in the shade, rose-gold where it catches the sky
    'la_atcha_tin': pk.make_ramp(['#262036', '#4A3E56', '#786674', '#A88E8E', '#D8B8A6', '#FFE4CA']),
    # weathered timber: the pontoon, the deck, the door, the pirogue
    'la_atcha_wood': pk.make_ramp(['#1A1220', '#32222A', '#4E3634', '#745240', '#A07854', '#D4AA7C']),
    # the heron: slate-blue body, grey-lilac neck
    'la_atcha_heron': pk.make_ramp(['#1A1C2C', '#2C3450', '#465678', '#6A7CA0', '#A0A8C4', '#D8D6E0']),
    # Spanish moss against the sunset: grey-olive, a warm grey where lit
    'la_atcha_moss': pk.make_ramp(['#2A282E', '#44444A', '#646460', '#8A8678', '#B0A48E', '#D8C8AC']),
    # the sunset mirrored in dark swamp water: deep violet, plum, rose, coral, gold
    'la_atcha_water': pk.make_ramp(['#140E2E', '#261A4A', '#46306A', '#76487C', '#A8607E', '#D88480', '#F4B48A',
                                    '#FFDC9C']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- layers: colour and coverage, so a thing can be mirrored at its own waterline

class Layer:
    def __init__(self):
        self.c = np.zeros((N, N, 3))
        self.a = np.zeros((N, N))

    def put(self, x, y, c, a=1.0):
        if not (0 <= x < N and 0 <= y < N) or a <= 0:
            return
        a = min(1.0, a)
        c = c if isinstance(c, np.ndarray) else col(c)
        if self.a[y, x] <= 0:
            self.c[y, x] = c
        else:
            self.c[y, x] = self.c[y, x] + (c - self.c[y, x]) * a
        self.a[y, x] = a + self.a[y, x] * (1 - a)

    def over(self, im):
        im += (self.c - im) * self.a[..., None]


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((c if isinstance(c, np.ndarray) else col(c)) - im[y, x]) * min(1.0, a)


# ---- the sky

HORIZON = 32          # the far shore's foot; the water begins on the next row
SUN = (18.0, 29.4, 3.6)


def sky_stops(art):
    if art:
        return [(0, '#7C70AA'), (6, '#9A80B2'), (12, '#C28CAC'), (18, '#E2989A'), (23, '#F2A47E'),
                (27, '#F8AE6C'), (30, '#FCBA6C'), (32, '#FFC474'), (63, '#FFC474')]
    return [(0, '#A294C4'), (6, '#B89CC2'), (12, '#D4A6B8'), (18, '#ECAEA2'), (23, '#F6B48C'),
            (27, '#FAB478'), (30, '#FCBC70'), (32, '#FFC474'), (63, '#FFC474')]


def sky_colour(art, x, y, deep=0.0):
    c = col(pk.stops_colour(sky_stops(art), y))
    if deep > 0 and y > 0:
        # a deepening dusk: each row takes some of the colour of a row above it
        c = c + (col(pk.stops_colour(sky_stops(art), max(0, y - 4))) - c) * deep
    # the glow round the sun, wide and low
    sx, sy, _ = SUN
    d = math.hypot((x - sx) / 26.0, (y - sy) / 9.0)
    if d < 1:
        c = c + (ramp('la_gold', 8.2) - c) * 0.6 * (1 - d) ** 2.0
    return c


def clouds(im, art, deep):
    """Long thin clouds, violet above and lit gold beneath: the art version only."""
    if not art:
        return
    for cx, cy, w, seed in ((40, 9, 13, 3), (14, 16, 9, 5), (50, 21, 7, 7)):
        for y in range(cy - 2, cy + 3):
            for x in range(int(cx - w - 3), int(cx + w) + 4):
                u = ((x - cx) / w) ** 2 + ((y - cy) / 1.3) ** 2 + 0.8 * (vnoise(x, y * 3, 3, seed) - 0.5)
                if u < 1:
                    lo = y >= cy
                    c = ramp('la_dusk', 7.6 + 0.12 * cy) if lo else ramp('la_dusk', 4.6 + 0.08 * cy)
                    c = c + (ramp('la_gold', 8.4) - c) * (0.45 if lo and cy > 12 else 0.0)
                    put(im, x, y, c, 0.7 * min(1.0, (1 - u) * 3))


def sun(im):
    sx, sy, r = SUN
    for y in range(int(sy - r - 1), HORIZON + 1):
        for x in range(int(sx - r - 1), int(sx + r + 2)):
            d = math.hypot(x + 0.5 - sx, y + 0.5 - sy)
            a = max(0.0, min(1.0, r + 0.5 - d))
            put(im, x, y, ramp('la_gold', 10.0 - 1.2 * max(0.0, (d - r * 0.45) / r)), a)


def far_shore(art):
    """The far shore: a low dark line of swamp trees in soft rounded clumps, with small flat-topped cypresses
    standing out of it at unlike heights and spacings, hazed toward the glow."""
    L = Layer()
    sx = SUN[0]
    tops = np.zeros(N)
    for x in range(N):
        h = 1.4 + 1.6 * vnoise(x, 0.5, 5.0, 4) + 0.9 * vnoise(x, 3.5, 2.2, 6)
        tops[x] = HORIZON + 0.5 - h
    # taller clumps of swamp trees here and there: flat-topped, of unlike width and spacing
    rnd = random.Random(9)
    x = rnd.uniform(0, 5)
    while x < N:
        w, h = rnd.uniform(1.8, 3.6), rnd.uniform(1.5, 3.2)
        for xx in range(int(x - w - 2), int(x + w + 3)):
            if 0 <= xx < N:
                u = abs(xx + 0.5 - x) / w
                if u < 1:
                    tops[xx] = min(tops[xx], HORIZON - 1.0 - h * math.sqrt(1 - u * u) - 0.7 * vnoise(xx, 9, 1.5, 3))
        x += rnd.uniform(6, 14)
    for x in range(N):
        glow = max(0.0, 1 - abs(x - sx) / 24.0)
        for y in range(int(tops[x]) - 1, HORIZON + 1):
            a = max(0.0, min(1.0, y + 1 - tops[x]))
            c = ramp('la_dusk', 2.4 + 1.6 * glow - 0.4 * (y >= HORIZON - 1))
            c = c + (ramp('la_cypress', 1.0) - c) * 0.3
            L.put(x, y, c, a)
    return L


# ---- the water

def water_base(art, x, y, deep):
    """The swamp's still colour: the sky mirrored about the far shore's foot, mixed toward a fixed rose, lilac and
    violet ramp, darker toward us."""
    j = y - HORIZON
    t = min(1.0, max(0.0, j / (N - HORIZON - 1)))
    src = sky_colour(art, x, max(0, HORIZON - j), deep)
    fixed = ramp('la_atcha_water', 6.6 - 4.4 * t - 0.6 * deep)
    c = src + (fixed - src) * (0.35 + 0.4 * t)
    return c


def sun_path():
    """The sun's broken path on the water: level dashes under the sun, wider toward us, fixed."""
    out = {}
    sx = SUN[0]
    rnd = random.Random(4)
    for y in range(HORIZON + 1, 52):
        j = y - HORIZON
        if j > 2 and rnd.random() < 0.3:
            continue
        h = 1.6 + 0.28 * j + rnd.uniform(-0.6, 0.6)
        off = rnd.uniform(-0.6, 0.6) * (0.5 + 0.1 * j)
        st = max(0.0, 1.0 - j / 21.0)
        for x in range(int(sx - h - 2), int(sx + h + 3)):
            a = max(0.0, min(1.0, h + 0.5 - abs(x + 0.5 - sx - off)))
            if a > 0.05:
                out[(x, y)] = a * (0.35 + 0.65 * st)
    return out


SUN_PATH = sun_path()


# ---- cypress trees

def clear_of_clock(x, y, art):
    """On the face nothing but sky may stand at x 12-52 in rows 4-24."""
    return art or not (12 <= x <= 52 and 4 <= y <= 24)


def tuft(L, cx, cy, w, h, seed, tone, rim, art):
    """A flat, ragged, feathery clump of a cypress crown: flat on top and rounded below, its edge broken into short
    level sprays with sky between them, its top edge catching the light."""
    for y in range(int(cy - h - 2), int(cy + h + 3)):
        for x in range(int(cx - w - 3), int(cx + w + 4)):
            if not clear_of_clock(x, y, art):
                continue
            dy = y + 0.5 - cy
            v = dy / (h * 0.65) if dy < 0 else dy / h
            u = ((x + 0.5 - cx) / w) ** 2 + v * v
            u += 0.9 * (vnoise(x * 1.2, y * 1.6, 1.6, seed) - 0.5)
            # level sprays: the edge breaks into short horizontal strokes
            spray = vnoise(x * 0.45, y * 3.0, 1.0, seed + 50)
            if u < 1 or (u < 1.35 and spray > 0.62):
                if u > 0.6 and spray < 0.28:
                    continue
                top = dy < -h * 0.2
                L.put(x, y, tone(1.1 if top else 0.35 + 0.35 * vnoise(x, y, 1.4, seed + 9)))
    if rim <= 0:
        return
    for x in range(int(cx - w - 3), int(cx + w + 4)):
        for y in range(max(0, int(cy - h - 2)), min(N, int(cy + h + 3))):
            if 0 <= x < N and L.a[y, x] > 0.5:
                if y == 0 or L.a[y - 1, x] < 0.5:
                    L.put(x, y, mix_np(tone(2.2), ramp('la_dusk', 7.6), 0.4), rim)
                break


def mix_np(a, b, t):
    return a + (b - a) * t


def trunk(L, cx, top, base, w_top, w_base, flare, flare_rows, seed, tone, lean=0.0, sun_dir=1, art=True):
    """A cypress trunk from `top` down to its waterline `base`: tapering upward, swelling at the foot into a fluted
    bottle `flare` pixels wider each side over the last `flare_rows` rows. sun_dir: the side toward the sun."""
    for y in range(top, base):
        t = (y - top) / max(1, base - top)
        w = w_top + (w_base - w_top) * t
        fr = max(0.0, (y - (base - flare_rows)) / flare_rows)
        half = w / 2 + flare * fr ** 2.2
        c0 = cx + lean * (1 - t) ** 2
        for x in range(int(c0 - half - 2), int(c0 + half + 3)):
            if not clear_of_clock(x, y, art):
                continue
            d = abs(x + 0.5 - c0)
            a = max(0.0, min(1.0, half + 0.5 - d))
            if a <= 0:
                continue
            side = (x + 0.5 - c0) / max(0.5, half)
            st = 0.8 + 0.6 * (side * sun_dir)
            # flutes: darker grooves running up the swollen foot, fading out above it
            if fr > 0.1 and math.sin((x + 0.5 - c0) * 2.1 / max(1.0, half / 2.5) + seed) > 0.6:
                st -= 0.6
            L.put(x, y, tone(st), a)
        # the sun-side edge catches a little light
        xe = int(math.floor(c0 + sun_dir * (half - 0.3)))
        if clear_of_clock(xe, y, art):
            L.put(xe, y, mix_np(tone(1.8), ramp('la_dusk', 6.4), 0.35), 0.55)


def limb(L, x0, y0, x1, y1, tone, art, thick=1):
    for i, (x, y) in enumerate(pk.line(x0, y0, x1, y1)):
        if clear_of_clock(x, y, art):
            L.put(x, y, tone(0.5))
        if thick > 1 and i < 3 and clear_of_clock(x, y + 1, art):
            L.put(x, y + 1, tone(0.3))


def knees(L, base, spots, tone):
    """Cypress knees: small blunt bumps of unlike height poking out of the water near a trunk."""
    for x, h, w in spots:
        for j in range(h):
            y = base - j
            ww = w if j < h - 1 else max(1, w - 1)
            for i in range(ww):
                L.put(x + i - (ww - 1) // 2, y, tone(0.8 + 0.4 * j), 1.0 if j < h - 1 or ww > 1 else 0.8)


def cypress_tone(haze):
    """A tone function for a cypress: deep green-black with the dusk's violet in it, hazed by distance."""
    def tone(st):
        c = ramp('la_cypress', 0.4 + 0.6 * st)
        c = c + (ramp('la_dusk', 1.6 + 0.4 * st) - c) * 0.35
        if haze:
            c = c + (ramp('la_dusk', 4.4) - c) * haze
        return c
    return tone


def tree_specs(art):
    """Each cypress: its trunk, limbs, crown tufts (x, y, half width, half height), moss (x, y, length) and knees
    (x, height, width)."""
    T = {}
    T['left'] = dict(
        cx=4.5, top=1, base=58, w_top=2.4, w_base=4.2, flare=5.5, flare_rows=15, haze=0.0, sun_dir=1, lean=-1.0,
        limbs=[(4, 5, 10, 3), (5, 11, 11, 9), (4, 16, -1, 14), (5, 19, 10, 18), (4, 8, -1, 6)]
        + ([(5, 6, 19, 3), (6, 13, 17, 10), (5, 21, 13, 21)] if art else []),
        tufts=[(3, 1, 5, 1.5), (9, 3, 3, 1.3), (0, 6, 3, 1.4), (10, 9, 2.4, 1.2), (5, 9, 3, 1.3), (0, 14, 3, 1.2),
               (9, 18, 2.4, 1.2), (5, 14, 2.5, 1.2)]
        + ([(15, 3, 5, 1.4), (20, 2, 3, 1.1), (16, 10, 3.5, 1.3), (13, 21, 3, 1.1)] if art else []),
        moss=[(1, 7, 10), (6, 10, 14), (10, 10, 8), (1, 15, 11), (9, 19, 10), (5, 15, 6), (3, 22, 7)]
        + ([(14, 4, 9), (19, 3, 6), (16, 11, 10), (13, 22, 8)] if art else []),
        knees=[(12, 2, 2), (15, 1, 1), (-1, 2, 2)])
    T['right'] = dict(
        cx=61.5, top=3, base=55, w_top=2.2, w_base=3.8, flare=4.2, flare_rows=13, haze=0.0, sun_dir=-1, lean=0.8,
        limbs=[(60, 10, 55, 8), (60, 18, 55, 16), (61, 7, 64, 5), (61, 14, 64, 12)]
        + ([(59, 8, 47, 5), (59, 15, 50, 13)] if art else []),
        tufts=[(60, 3, 4.5, 1.5), (55, 8, 3, 1.3), (63, 6, 2.5, 1.3), (55, 16, 2.6, 1.2), (63, 12, 2.5, 1.2),
               (59, 12, 2.5, 1.2)]
        + ([(48, 5, 4.5, 1.4), (43, 3, 3, 1.1), (50, 13, 3, 1.2)] if art else []),
        moss=[(55, 9, 12), (57, 9, 7), (62, 13, 9), (56, 17, 9), (63, 7, 6), (60, 13, 5)]
        + ([(47, 6, 9), (51, 6, 6), (50, 14, 8)] if art else []),
        knees=[(52, 2, 2), (49, 1, 1)])
    T['midleft'] = dict(
        cx=12.0, top=(18 if art else 26), base=42, w_top=1.0, w_base=1.6, flare=1.8, flare_rows=5, haze=0.22,
        sun_dir=1, lean=0.0, limbs=[],
        tufts=[(12, 26, 2.2, 0.9), (11, 28, 3, 0.9), (13, 30, 2.6, 0.9), (12, 32, 1.8, 0.8)] if not art else
        [(12, 18, 3.5, 1.0), (14, 21, 3, 0.9), (10, 23, 2.5, 0.9), (13, 26, 2.5, 0.8)],
        moss=[(10, 31, 4), (14, 30, 3)] if not art else [(10, 24, 5), (14, 22, 4)], knees=[(15, 1, 1)])
    return T


def draw_tree(spec, art):
    tone = cypress_tone(spec['haze'])
    L = Layer()
    for (x0, y0, x1, y1) in spec['limbs']:
        limb(L, x0, y0, x1, y1, tone, art, thick=2 if not spec['haze'] else 1)
    trunk(L, spec['cx'], spec['top'], spec['base'], spec['w_top'], spec['w_base'], spec['flare'],
          spec['flare_rows'], 3, tone, spec['lean'], spec['sun_dir'], art)
    for i, (cx, cy, w, h) in enumerate(spec['tufts']):
        tuft(L, cx, cy, w * 1.15, h * (1.7 if not spec['haze'] else 1.2), 11 + i, tone, 0.5 if not spec['haze'] else 0.3,
             art)
    knees(L, spec['base'], spec['knees'], tone)
    return L


# ---- Spanish moss: clumps of long grey beards hanging from the crowns, swaying in a breath of air

def moss_may_move(x, y, art):
    """Moss may sway in the side columns, or anywhere below row 28; on the face, never beside the clock."""
    return art or x <= 9 or x >= 55 or y >= 28


def moss(L, spec, art, sway, haze=0.0):
    """Each clump: a short broad root under the tuft that parts into two or three beards of unlike length, each
    wavering a little, thinning to a wisp; lit a little on the sun's side."""
    for i, (x0, y0, ln) in enumerate(spec['moss']):
        rnd = random.Random(31 + i * 7 + int(x0) * 3)
        beards = [(0.0, ln), (rnd.choice((-1, 1)) * rnd.uniform(1.0, 1.5), max(3, int(ln * rnd.uniform(0.5, 0.7)))),
                  (rnd.uniform(-0.5, 0.5), max(2, int(ln * rnd.uniform(0.3, 0.45))))]
        for k, (dx, sl) in enumerate(beards):
            for j in range(sl):
                t = j / max(1, sl - 1)
                off = dx * min(1.0, j / 2.5) + sway * (j / max(1.0, ln)) ** 1.2 + 0.35 * math.sin(j * 1.1 + i * 2 + k)
                fx = x0 + 0.5 + off
                width = 0.75 + 0.9 * max(0.0, 1 - j / 3.0) + 0.25 * (1 - t)
                st = 3.0 + 0.8 * (1 - t) - 0.5 * k + 0.7 * (vnoise(x0 * 3 + k * 5, y0 + j, 1.4, 5) - 0.5)
                c = ramp('la_atcha_moss', st)
                if haze:
                    c = c + (ramp('la_dusk', 4.4) - c) * haze
                tip = 1.0 if t < 0.7 else max(0.25, 1 - (t - 0.7) * 2.2)
                for x in range(int(fx - width - 1), int(fx + width + 2)):
                    a = max(0.0, min(1.0, width - abs(x + 0.5 - fx) + 0.25))
                    if a > 0.05:
                        L.put(x, y0 + j, c, a * tip)


# ---- the houseboat

WL = 54               # the first row of water under the hull
HULL = (22, 54)       # the pontoon's ends
CABIN = (31, 51)      # the cabin's walls
RAIL_Y = 45           # the porch rail's top
LANTERN = (30, 39)


def houseboat(art):
    L = Layer()
    T, W, M = 'la_atcha_teal', 'la_atcha_wood', 'la_atcha_tin'
    x0, x1 = HULL
    # the pontoon: a lit deck edge, weathered planks, darker toward the water
    for x in range(x0, x1 + 1):
        L.put(x, 49, ramp(W, 6.4 + 0.5 * vnoise(x, 49, 3, 2)))
        L.put(x, 50, ramp(W, 3.6 + 0.6 * vnoise(x * 2, 50, 4, 3)))
        L.put(x, 51, ramp(W, 3.0 + 0.6 * vnoise(x * 2, 51, 4, 3)))
        if x0 < x < x1:
            L.put(x, 52, ramp(W, 2.2 + 0.4 * vnoise(x * 2, 52, 4, 3)))
        if x0 + 1 < x < x1 - 1:
            L.put(x, 53, ramp(W, 1.4))
    # a plank seam along the hull
    for x in range(x0 + 1, x1):
        if x % 7 != 3:
            L.put(x, 51, ramp(W, 2.2), 0.6)
    # the cabin's walls: faded teal clapboard, its rows shading by turns, weathered in patches
    cx0, cx1 = CABIN
    for y in range(38, 49):
        for x in range(cx0, cx1 + 1):
            st = 5.0 - 0.55 * (y % 2) + 0.9 * (vnoise(x, y, 4, 8) - 0.5)
            st += 0.9 * max(0.0, 1 - (x - cx0) / 8.0)          # the sunward end is warmest
            if y == 38:
                st -= 1.4                                        # the eave's shadow
            L.put(x, y, ramp(T, st))
        # the corner boards
        L.put(cx0, y, ramp(T, 7.2 - 0.6 * (y == 38)))
        L.put(cx1, y, ramp(T, 3.4))
    # the door: plain dark planks, near the porch
    for y in range(41, 49):
        for x in range(34, 37):
            L.put(x, y, ramp(W, 2.0 + 0.5 * (x == 34) + 0.3 * (y == 41)))
    for y in range(40, 49):
        L.put(33, y, ramp(T, 6.6))
        L.put(37, y, ramp(T, 6.0))
    for x in range(33, 38):
        L.put(x, 40, ramp(T, 6.8))
    # the one lit window: warm, a little brighter at the top, in a pale frame
    for y in range(40, 45):
        for x in range(42, 47):
            edge = x in (42, 46) or y in (40, 44)
            if edge:
                L.put(x, y, ramp(T, 7.0 if y != 44 else 6.2))
            else:
                L.put(x, y, ramp('la_window', 8.8 - 0.7 * (y - 41)))
    # the roof: rust-streaked tin seen from a little above, its ridge catching the sky
    for y in range(34, 38):
        xa, xb = (cx0 - 1, cx1 + 1) if y == 37 else (cx0 + (37 - y) // 2, cx1 - (37 - y) // 2)
        for x in range(xa, xb + 1):
            st = 6.6 - 0.5 * (y - 34) + 0.35 * ((x % 3) == 0) - 0.25 * ((x % 3) == 2)
            rust = vnoise(x * 0.8, y * 3, 3, 21)
            c = ramp(M, st)
            if rust > 0.62:
                c = c + (ramp('la_river', 4.4) - c) * min(0.6, (rust - 0.62) * 3)
            if y == 37:
                c = ramp(M, 2.4)                                  # the eave's edge, in shade
            L.put(x, y, c)
    for x in range(cx0 + 2, cx1 - 1):
        L.put(x, 34, ramp(M, 8.4 - 0.6 * (x > 46)))           # the ridge
    # the stovepipe at the far end of the roof
    for y in range(30, 34):
        L.put(47, y, ramp('la_iron', 3.4))
        L.put(48, y, ramp('la_iron', 1.6))
    L.put(47, 30, ramp('la_iron', 5.0))
    L.put(48, 30, ramp('la_iron', 3.0))
    # the porch: deck, a level rail over alternating balusters, a flush corner post
    for x in range(x0, cx0):
        L.put(x, 49, ramp(W, 7.0 + 0.4 * vnoise(x, 49, 2, 4)))
        L.put(x, RAIL_Y, ramp(W, 7.4 - 0.3 * (x == x0)))
        for y in range(RAIL_Y + 1, 49):
            if x == x0 or (x - x0) % 2 == 0:
                L.put(x, y, ramp(W, 5.6 if x != x0 else 6.4))
    # the chair against the wall: a slatted back above the rail, its seat behind the balusters
    L.put(29, 43, ramp(W, 5.4))
    L.put(29, 44, ramp(W, 4.8))
    L.put(28, 44, ramp(W, 4.0))
    # the lantern hanging from the eave: hook, lamp, its warm glow on the wall and the deck
    lx, ly = LANTERN
    L.put(lx, ly - 1, ramp('la_iron', 2.0))
    L.put(lx, ly, ramp('la_lamp', 9.6))
    L.put(lx, ly + 1, ramp('la_lamp', 6.4))
    for (gx, gy, a) in ((cx0, ly, 0.4), (cx0, ly + 1, 0.35), (cx0 + 1, ly, 0.2), (lx - 1, ly, 0.25),
                        (lx, ly + 2, 0.2), (cx0, ly + 2, 0.25)):
        if L.a[gy, gx] > 0:
            L.put(gx, gy, ramp('la_lamp', 7.0), a)
    # the mooring line to the cypress at the bow
    for (x, y) in ((55, 49), (56, 49), (57, 50), (58, 50)):
        L.put(x, y, ramp(W, 4.6), 0.7)
    return L


PIROGUE_WL = 58       # the first row of water under the pirogue


def pirogue():
    """A slim dark pirogue tied off the porch, lying out on the sunlit water, its pointed ends rising a little."""
    L = Layer()
    W = 'la_atcha_wood'
    y = PIROGUE_WL
    for x in range(12, 30):
        L.put(x, y - 3, ramp(W, 5.8 + 0.6 * vnoise(x, 1, 3, 6)) if 13 <= x <= 28 else ramp(W, 4.6))   # the gunwale
        if 13 <= x <= 28:
            L.put(x, y - 2, ramp(W, 2.4 + 0.4 * (x < 16)))
        if 15 <= x <= 26:
            L.put(x, y - 1, ramp(W, 1.4))
    L.put(11, y - 4, ramp(W, 4.6))
    L.put(30, y - 4, ramp(W, 4.6))
    # a paddle lying in it
    for x in range(17, 23):
        L.put(x, y - 4, ramp(W, 6.6 if x < 20 else 5.0), 0.9)
    # its painter, up to the porch's corner post
    for (x, yy) in ((21, 54), (21, 53), (22, 52), (22, 51)):
        L.put(x, yy, ramp(W, 5.0), 0.6)
    return L


# ---- reflections

def mirror(L, W, b, amp, strength=0.7, squash_after=None, squash=1.0, deep=None):
    """L mirrored at its waterline W (the first row of water), swayed in pairs of rows by whole pixels and mixed
    toward the deep water, as a new layer."""
    R = Layer()
    deep = deep if deep is not None else ramp('la_atcha_water', 1.2)
    for y in range(W, N):
        j = y - W
        if squash_after is not None and j > squash_after:
            sy = W - 1 - squash_after - (j - squash_after) * squash
        else:
            sy = W - 1 - j
        sy0 = int(round(sy))
        if sy0 < 0:
            continue
        pair = j // 2
        sw = int(round(amp * math.sin(2 * math.pi * (2 * b / BEATS + pair * 0.37))))
        fade = max(0.0, 1.0 - j / 16.0)
        for x in range(N):
            sx = min(N - 1, max(0, x + sw))
            a = L.a[sy0, sx]
            if a <= 0:
                continue
            c = L.c[sy0, sx]
            warm = max(0.0, min(1.0, (c[0] - c[2] - 60) / 80.0))
            c = c + (deep - c) * (0.55 - 0.3 * warm)
            R.c[y, x] = c
            R.a[y, x] = a * strength * (0.45 + 0.55 * fade)
    return R


def quiver(b):
    """How strongly the reflections waver at pose b: still at frame 0, stirred by the heron and the fish."""
    return 1.2 * pk.hold(b, BEATS, (7, 11), (25, 30))


# ---- the heron: hand-drawn sprites, facing left; mirrored for the other way, never rotated

HERON = {
    'stand': ['..WK.....',
              'BBWWKK...',
              '...W.....',
              '....W....',
              '....W....',
              '...wGG...',
              '...wGGgG.',
              '....GgGDD',
              '.....GDD.',
              '.....L...',
              '.....L...',
              '....LL...'],
    'stretch': ['B........',
                '.BWK.....',
                '..WWKK...',
                '...W.....',
                '...W.....',
                '....W....',
                '....W....',
                '...wGG...',
                '...wGGgG.',
                '....GgGDD',
                '.....GDD.',
                '.....L...',
                '.....L...',
                '....LL...'],
    'crouch': ['..WK.....',
               'BBWWKK...',
               '...wGG...',
               '...wGGgG.',
               '....GgGDD',
               '.....GDD.',
               '....L....',
               '....LL...'],
    'lift': ['.......gD...',
             '......gGD...',
             '..WK.gGD....',
             'BBWWwGGG....',
             '...wGGgGDD..',
             '....GGGD....',
             '.....L.L....',
             '....L...L...'],
    'up': ['........gD......',
           '.......gGD......',
           '......gGGD......',
           '..WK.gGGD.......',
           'BBWWwGGGGGDLLLL.',
           '....wGGGD.......'],
    'down': ['..WK............',
             'BBWWwGGGGGDLLLL.',
             '....wGGGGD......',
             '.....gGGD.......',
             '......gGD.......',
             '.......DD.......'],
    'glide': ['..WK............',
              'BBWWwGGGGGGDLLLL',
              '....wgGGGGGD....',
              '.....gGGGGDD....',
              '......DGGD......',
              '........D.......'],
    'flare': ['....gD.....',
              '....gGD....',
              '..WKgGD....',
              'BBWWGGGD...',
              '...wGGGGDD.',
              '....GGDD...',
              '...L.L.....',
              '..L...L....'],
}
# where each sprite's feet (or, in flight, its body's middle) are: the pixel laid at the path's point
ANCHOR = {'stand': (5, 11), 'stretch': (5, 13), 'crouch': (5, 7), 'lift': (6, 7), 'up': (7, 4),
          'down': (7, 1), 'glide': (7, 1), 'flare': (5, 7)}


def heron_legend():
    H = 'la_atcha_heron'
    return {'B': col('#D8A84C'), 'W': ramp(H, 9.0), 'w': ramp(H, 6.6), 'K': ramp(H, 0.6), 'G': ramp(H, 5.2),
            'g': ramp(H, 7.4), 'D': ramp(H, 2.6), 'L': col('#4A4436')}


# the story: (pose, x, y, facing) a beat, the point being the anchor's place; None when out of sight
REST = (25, 44)


def heron_at(b):
    if b in (0, 1, 2, 3, 6, 31):
        return ('stand',) + REST
    if b in (4, 5):
        return ('stretch',) + REST
    if b == 7:
        return ('crouch',) + REST
    if b == 30:
        return ('crouch',) + REST
    flight = {
        8: ('lift', 23, 41),
        9: ('down', 19, 39),
        10: ('up', 15, 40),
        11: ('down', 12, 40),
        12: ('glide', 9, 42),
        13: ('glide', 5, 42),
        14: ('glide', 1, 42),
        19: ('glide', 67, 29),
        20: ('glide', 63, 29),
        21: ('glide', 59, 29),
        22: ('up', 55, 31),
        23: ('down', 51, 30),
        24: ('glide', 47, 30),
        25: ('glide', 43, 31),
        26: ('glide', 39, 32),
        27: ('glide', 35, 34),
        28: ('flare', 30, 40),
        29: ('flare', 26, 44),
    }
    return flight.get(b)


def heron(im, b, behind_left, behind_right):
    """Lay the heron at pose b, hidden where it passes behind the near cypresses (their coverage given)."""
    h = heron_at(b)
    if not h:
        return
    pose, px, py = h
    rows = HERON[pose]
    ax, ay = ANCHOR[pose]
    leg = heron_legend()
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch not in leg:
                continue
            x, y = px - ax + i, py - ay + j
            if not (0 <= x < N and 0 <= y < N):
                continue
            hide = max(behind_left[y, x], behind_right[y, x])
            put(im, x, y, leg[ch], 1.0 - hide)


def wake(im, b):
    """The faint wake where the heron glides low: a pale streak on the water under its path, fading over three
    poses behind it."""
    for bb in (12, 13, 14):
        age = b - bb
        if not 0 <= age <= 3:
            continue
        _, px, py = heron_at(bb)
        a = (0.55, 0.4, 0.25, 0.12)[age]
        for i in range(-1, 4):
            x, y = px + i, py + 4
            put(im, x, y, ramp('la_atcha_water', 7.6), a * (1 - abs(i - 1) / 4))


# ---- the fish rises: a silver glint, then rings spreading

FISH = (42.0, 60.0, 17)      # where, and the pose it rises at


def rings(im, b):
    fx, fy, b0 = FISH
    age = b - b0
    if age < 0 or age > 7:
        return
    if age == 0:
        put(im, int(fx), int(fy) - 1, ramp('la_atcha_water', 7.8), 0.8)
        put(im, int(fx), int(fy), ramp('la_atcha_water', 7.0), 0.7)
        return
    # two rings, the second following three poses behind; each strongest at its near and far arcs and faint at
    # its sides, so it reads as ripples on the water rather than a drawn ring
    for lag, weight in ((0, 1.0), (3, 0.6)):
        ag = age - lag
        if ag < 1:
            continue
        r = 0.8 + 0.8 * ag
        st = max(0.0, 1 - ag / 8.0) * weight
        for y in range(int(fy - r) - 1, int(fy + r) + 2):
            for x in range(int(fx - 3 * r) - 1, int(fx + 3 * r) + 2):
                ex, ey = (x + 0.5 - fx - 0.5) / 2.2, (y + 0.5 - fy - 0.5) / 0.8
                d = math.hypot(ex, ey)
                a = max(0.0, 1 - abs(d - r) * 1.3)
                if a > 0.05:
                    across = abs(ey) / max(0.5, d)
                    put(im, x, y, ramp('la_atcha_water', 7.4), 0.6 * a * st * (0.25 + 0.75 * across))


# ---- a frame

_STATIC = {}


def statics(art):
    if art not in _STATIC:
        specs = tree_specs(art)
        trees = {k: draw_tree(s, art) for k, s in specs.items()}
        _STATIC[art] = dict(specs=specs, trees=trees, shore=far_shore(art), boat=houseboat(art), pirogue=pirogue())
    return _STATIC[art]


def deepen(b):
    """How far the dusk has deepened at pose b: a little, and back by the loop's end."""
    return 0.35 * pk.hold(b, BEATS, (6, 16), (22, 31))


def sway_of(b):
    """The breath of air in the moss: out over a few poses and back."""
    return 1.4 * pk.hold(b, BEATS, (11, 15), (19, 25))


def frame(k, art):
    b = beat(k)
    S = statics(art)
    deep = deepen(b) if art else 0.0
    im = np.zeros((N, N, 3))
    for y in range(N):
        for x in range(N):
            if y <= HORIZON:
                im[y, x] = sky_colour(art, x, y, deep)
            else:
                im[y, x] = water_base(art, x, y, deepen(b))
    clouds(im, art, deep)
    sun(im)
    S['shore'].over(im)
    # the sun's path on the water, and the far shore's dark mirror under it
    for (x, y), a in SUN_PATH.items():
        if 0 <= x < N:
            put(im, x, y, ramp('la_gold', 9.0 - 0.12 * (y - HORIZON)), a)
    amp = quiver(b)
    mirror(S['shore'], HORIZON + 1, b, 0, strength=0.6).over(im)
    # the trees and the boat, far to near, each with its reflection
    spec = S['specs']
    for key in ('midleft',):
        mirror(S['trees'][key], spec[key]['base'], b, amp, strength=0.55).over(im)
        S['trees'][key].over(im)
        m = Layer()
        moss(m, spec[key], art, 0.0, haze=spec[key]['haze'])
        m.over(im)
    boat = S['boat']
    mirror(boat, WL, b, amp, strength=0.75, squash_after=3, squash=1.6).over(im)
    boat.over(im)
    # the waterline cut along the hull
    for x in range(HULL[0] + 1, HULL[1]):
        put(im, x, WL, ramp('la_atcha_water', 6.8), 0.45)
    mirror(S['pirogue'], PIROGUE_WL, b, amp, strength=0.6).over(im)
    S['pirogue'].over(im)
    for x in range(14, 28):
        put(im, x, PIROGUE_WL, ramp('la_atcha_water', 6.8), 0.35)
    sw = sway_of(b)
    near = {}
    for key in ('right', 'left'):
        mirror(S['trees'][key], spec[key]['base'], b, amp, strength=0.7).over(im)
        L = S['trees'][key]
        m = Layer()
        moss(m, spec[key], art, sw * (1 if key == 'left' else -1))
        still = Layer()
        moss(still, spec[key], art, 0.0)
        for y in range(N):
            for x in range(N):
                if not moss_may_move(x, y, art):
                    m.c[y, x], m.a[y, x] = still.c[y, x], still.a[y, x]
        near[key] = L
        near[key + '_moss'] = m
    # the heron flies in front of the boat and the small trees, behind the near ones
    heron(im, b, near['left'].a, near['right'].a)
    wake(im, b)
    rings(im, b)
    for key in ('right', 'left'):
        near[key].over(im)
        near[key + '_moss'].over(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            b = beat(k)
            if b not in poses:
                poses[b] = np.clip(frame(k, art), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'swamp')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'sunset': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
