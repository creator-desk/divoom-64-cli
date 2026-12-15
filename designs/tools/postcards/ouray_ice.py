"""ouray-ice: Ice Park, a design of the Colorado series.

The picture. Late winter in the narrow gorge at Ouray, seen on a diagonal from the creek: one wall faces us and runs
away to the right, its rim and its foot both falling as it recedes, the far reach of its rock hazed in the gorge's
blue air. The wall is hung with thick flows of frozen water: wide bulging pillars and smears of blue and white ice of
unlike width and length, built of lumps lit from the sky above and the left with blue creases between them and a few
big rolls across, running from the rim down to aprons of ice on the creek, with dark wet red rock showing between
them in irregular slots. The nearest flow, at the left edge, lies deeper in the gorge's shade. The top of the gorge is
red rock lit warm red-orange by the sun, with a cornice of snow and a few small spruce on its rim against a deep blue
sky strip. At the bottom the creek is frozen and snow-covered, blue in the gorge's shade, with a winding line of
clear blue ice and a few snow-capped boulders. Two small climbers are on the ice: a lead climber partway up the widest
pillar, in a red jacket and a cream helmet, and a belayer at its foot in a yellow jacket and a red helmet. The rope
runs from the belayer up through two ice screws to the leader. No faces, no brands, no signs or lettering.

Something alive. The leader swings an ice tool back and strikes it in higher, ice chips spraying and falling; kicks a
foot in, steps up and rests; then climbs gently back down to the first stance and changes tools back. The rope pays
out as the leader steps up, the belayer's arm lifting to feed it, and is taken in again on the way down. A little
spindrift pours over the rim and falls away down the bare rock. The sunlight on the rim warms from red to orange-gold
and eases back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the leader paused on the ice, both tools in, the belayer
holding. The swing back (poses 6-7), the strike and the chips (8-11), the kick (10-11), the step up with the belayer
feeding (12-13), the rest (14-21), the step down in two moves with the belayer taking in (22-25), the tools changed
back (26-27) and quiet. The spindrift spills from pose 13 and its tail has fallen away by pose 30. The climbers are
fixed hand-drawn sprites, never rotated, with no face and no eye pixel; every pose lasts at least two poses.

The Colorado series' look: the ramps co_sky, co_alpenglow, co_snow, co_rock, co_spruce, co_ice and the helpers
warm_snow() and sun_snow() are maroon_bells_snow.py's, copied as they are; the clock and date are the series' warm
white and alpenglow pink (TEXT). This picture adds co_ouray_stone (the gorge's red rock in shade), co_ouray_flow (the
frozen flows' blue and white), co_ouray_rope (the rope), co_ouray_red and co_ouray_gold (the jackets).

The face. The same wall seen a little further back: its near end rises steeply in the left column, and across the
middle its rim dips to just under the date, so the clock and the date sit on still, deep-blue sky with no box. Nothing
changes at x 10-54 above row 28: the rim's warming shows only below and beside that space, the spindrift pours in the
right-hand column, and the ice flows, the climbers and the creek lie below the rim.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'ouray-ice'
FRAMES, SPEED = 48, 200
META = {"title": "Ice Park", "category": "nature",
        "description": "Two small climbers on a gorge wall hung with thick blue ice at Ouray, the red rim lit by the "
                       "sun, a frozen creek below. #colorado #iceclimbing #pixelart"}
# the series' pair: a warm white clock and an alpenglow-pink date
TEXT = ('#FFFAF0', '#FFC4D6')

# ---- the Colorado series' light (as in maroon_bells_snow.py)

pk.register_ramps({
    'co_sky': pk.make_ramp(['#061A5A', '#0C2A80', '#1640A4', '#2458C0', '#4078D2', '#74A2E2', '#B4D2F2',
                            '#E2F0FC']),
    'co_alpenglow': pk.make_ramp(['#4A1838', '#8C2E58', '#CC5274', '#F08294', '#FFAAA8', '#FFCCB8', '#FFE6CC',
                                  '#FFF6E4']),
    'co_snow': pk.make_ramp(['#0E1E5E', '#1C3486', '#2E50AA', '#4C72C6', '#7C9ADC', '#AEC4EC', '#D8E4F6',
                             '#F6FAFF']),
    'co_rock': pk.make_ramp(['#1A0A1C', '#341024', '#561A2E', '#7A2834', '#A0383A', '#C4543E', '#E07A50',
                             '#F4A672']),
    'co_spruce': pk.make_ramp(['#030D14', '#071A20', '#0C2828', '#143830', '#1E4A3A', '#2E6046', '#467A56']),
    'co_ice': pk.make_ramp(['#0A2A64', '#14488C', '#2270AE', '#3E9CC8', '#7ECAE0', '#C4ECF2', '#EEFCFC']),
})

# ---- this picture's materials

pk.register_ramps({
    # the gorge's red rock in shade, under blue skylight: near-black plum, maroon, rust, a dull brick
    'co_ouray_stone': pk.make_ramp(['#140A16', '#24101E', '#381626', '#4E1E2C', '#682A32', '#823838', '#9C4A3E',
                                    '#B46048']),
    # the frozen flows in shade: deep blue in the hollows, steel blue, sky blue, pale aqua, white
    'co_ouray_flow': pk.make_ramp(['#0E2656', '#1A407C', '#285E9E', '#3E80BA', '#64A2D0', '#92C2E2', '#BCDCEE',
                                   '#DEF0F8', '#F6FCFF']),
    # the rope: a deep magenta, its lit side brighter
    'co_ouray_rope': pk.make_ramp(['#3A0A2E', '#7A1452', '#B42476', '#E04C9A', '#F88CC0']),
    # the jackets: a bright red and a bright yellow, each from shade to light
    'co_ouray_red': pk.make_ramp(['#5A0E12', '#9A1A1A', '#D42C22', '#F05434', '#FF8A5C']),
    'co_ouray_gold': pk.make_ramp(['#6A4A08', '#B07C0C', '#E8B21C', '#FFD440', '#FFEC8C']),
})


def ramp(name, step):
    return pk.shade(name, step)


def vnoise(x, y, scale=4.0, seed=0):
    return pk.vnoise(x, y, scale, seed)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def warm_snow(t):
    """Snow in the sun, t 0..1: a cool white, through alpenglow pink, to a peach-gold cream."""
    if t < 0.5:
        return mix(ramp('co_snow', 9.2), ramp('co_alpenglow', 6.6), t * 2)
    return mix(ramp('co_alpenglow', 6.6), ramp('co_alpenglow', 8.6), (t - 0.5) * 2)


def sun_snow(t):
    """Sunlit snow on the ground, t 0..1: from the blue at a shadow's edge, through lilac-pink, to a warm cream."""
    if t < 0.5:
        return mix(ramp('co_snow', 6.0), mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), t * 2)
    return mix(mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), ramp('co_alpenglow', 8.2), (t - 0.5) * 2)


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 3 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 3.0)


CALM = np.array([[calm_zone(x, y) for x in range(N)] for y in range(N)])


def interp(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[0][1] if x < pts[0][0] else pts[-1][1]


# ---- each version's lines

GEO = {
    True: dict(
        # the wall's rim against the sky: high at the left, near us, falling away to the right where the gorge bends
        rim=[(-1, 6.0), (8, 6.4), (16, 6.8), (24, 7.8), (32, 9.0), (40, 10.6), (47, 12.6), (53, 14.8), (58, 16.6),
             (65, 18.4)],
        # the wall's foot on the creek, falling toward us at the left
        base=[(-1, 57.6), (12, 57.0), (24, 55.8), (36, 54.0), (46, 52.2), (54, 50.6), (65, 49.4)],
        lit=4.4,                                 # how deep the sun's band reaches below the rim
        # the flows, left to right: (top centre, top row, top half-width, foot centre, foot half-width, seed)
        flows=[(6.0, 6.4, 6.6, 6.6, 9.4, 3), (27.6, 8.4, 6.6, 27.0, 9.0, 7), (16.0, 32.0, 1.4, 16.4, 3.6, 5),
               (41.4, 11.0, 2.6, 42.6, 5.4, 11), (52.0, 14.4, 1.7, 52.2, 3.2, 13)],
        # thin smears of ice on the rock between the flows: (x, top row, bottom row, half-width, seed)
        smears=[(35.0, 30.0, 44.0, 1.1, 23)],
        spruce=[(9, 'a'), (19, 'b'), (35, 'c')],
        leader=(28, 32),                         # the leader's resting sprite's top-left
        belayer=(18, 50),                        # the belayer's sprite's top-left
        screws=[(24, 46), (27, 40)],
        spin=(56.4, 14.6, 34.0),                 # the spindrift's column, from the rim to where it fades
        creek=[(-1, 62.0), (10, 61.0), (22, 59.6), (34, 58.0), (46, 56.0), (56, 53.4), (65, 52.0)],
        boulders=[(5.0, 61.6, 3.0, 2.2), (40.0, 58.0, 2.4, 1.8), (51.0, 55.6, 2.0, 1.6)],
    ),
    False: dict(
        # the near end of the wall rises in the left column; across the middle the rim lies under the date
        rim=[(-1, -6.0), (3, 2.0), (6, 9.0), (9, 17.0), (11, 23.0), (13, 26.6), (20, 27.6), (32, 28.4), (44, 29.6),
             (52, 31.0), (58, 33.4), (65, 35.6)],
        base=[(-1, 58.0), (12, 57.6), (24, 57.0), (36, 56.0), (46, 55.0), (54, 54.0), (65, 53.2)],
        lit=2.8,
        flows=[(3.0, 4.0, 3.4, 6.0, 11.6, 3), (29.0, 28.6, 6.0, 28.0, 10.0, 7), (44.0, 30.4, 4.0, 44.4, 6.0, 11)],
        smears=[],
        spruce=[(56, 'c')],
        leader=(29, 38),
        belayer=(19, 52),
        screws=[(25, 50), (28, 45)],
        spin=(58.6, 33.0, 46.0),
        creek=[(-1, 62.4), (10, 61.6), (22, 60.8), (34, 59.8), (46, 58.6), (56, 57.0), (65, 56.0)],
        boulders=[(5.0, 62.2, 2.6, 1.8), (40.0, 60.0, 2.2, 1.6), (51.0, 58.0, 1.8, 1.4)],
    ),
}


def rim(art, x):
    return interp(GEO[art]['rim'], x) + 0.9 * (vnoise(x, 0, 1.8, 11) - 0.5)


def base(art, x):
    return interp(GEO[art]['base'], x) + 0.6 * (vnoise(x, 0, 2.4, 12) - 0.5)


# ---- the story, by pose (32 a loop)

GLOW_RISE, GLOW_FALL = (2, 10), (18, 28)       # the rim's light warms, holds, and eases back


def glow(p):
    """How warm the rim's light is at pose p, 0..1, in eighths."""
    return round(pk.hold(p, BEATS, GLOW_RISE, GLOW_FALL) * 8) / 8


# the leader at each pose: (sprite, rows up from the resting stance)
LEADER_SEQ = (['rest'] * 6 + ['cock'] * 2 + ['strike'] * 2 + ['kick'] * 2 + ['high'] * 10 + ['high'] * 4 +
              ['rest'] * 6)
LEADER_UP = [0] * 12 + [2] * 10 + [1] * 2 + [0] * 8
BELAYER_SEQ = ['hold'] * 10 + ['feed'] * 4 + ['hold'] * 8 + ['take'] * 4 + ['hold'] * 6
assert len(LEADER_SEQ) == len(LEADER_UP) == len(BELAYER_SEQ) == BEATS


# ---- sky and wall

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead, saturated cobalt at the rim."""
    if not art:                                   # the face's taller sky, a little lighter toward the rim
        return [(0, ramp('co_sky', 1.6)), (6, ramp('co_sky', 2.3)), (16, ramp('co_sky', 3.0)),
                (30, ramp('co_sky', 3.6)), (63, ramp('co_sky', 3.6))]
    return [(0, ramp('co_sky', 1.4)), (4, ramp('co_sky', 2.0)), (10, ramp('co_sky', 2.8)), (63, ramp('co_sky', 3.0))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# crag faces of the wall: (x, y) seeds of large leaning facets, each with its own tone
_CRAGS = {}


def crags(art):
    if art not in _CRAGS:
        rnd = random.Random(41 if art else 43)
        pts = []
        for _ in range(46):
            pts.append((rnd.uniform(-2, 62), rnd.uniform(0, 60), rnd.uniform(-1.0, 1.0)))
        _CRAGS[art] = pts
    return _CRAGS[art]


def crag_at(art, x, y):
    """The facet a pixel lies on, and how near it is to the facet's upper-left edge (for a lit bevel)."""
    best, second, tone = 1e9, 1e9, 0.0
    for cx, cy, t in crags(art):
        d = math.hypot((x - cx) * 0.8, (y - cy) * 1.25 + 0.35 * (x - cx))
        if d < best:
            best, second, tone = d, best, t
        elif d < second:
            second = d
    return tone, second - best


def stone(art, x, y, w):
    """The gorge's red rock at a pixel: shaded maroon and rust in large leaning facets, each facet's upper edge a
    step lighter, and the upper rim lit red-orange (w 0) to orange-gold (w 1). Returns a colour, or None above the
    rim. On the face the wall behind the clock is kept smooth and dark."""
    top = rim(art, x + 0.5)
    if y + 0.5 < top:
        return None
    d = y + 0.5 - top
    quiet = 1.0
    tone, edge = crag_at(art, x + 0.5, y + 0.5)
    fine = vnoise(x, y, 2.5, 22)
    base_t = 2.9
    t = base_t + quiet * (1.3 * tone + 0.6 * (fine - 0.5))
    if edge < 1.0:
        t -= 0.9 * quiet * (1 - edge)                        # the crack between facets
    elif edge < 2.2:
        t += 0.5 * quiet                                     # a facet's lit edge
    t -= 0.4 * smoothstep((d - 10) / 30)                     # darker toward the shaded foot
    c = mix(ramp('co_ouray_stone', t), ramp('co_snow', 1.6 + 0.5 * (t - 3.0)), 0.14)    # in blue skylight
    if art:                                     # the far reach of the wall, hazed in the gorge's blue air
        c = mix(c, mix(ramp('co_snow', 4.0 + 0.4 * (t - 3.0)), ramp('co_rock', 3.6 + 0.4 * (t - 3.0)), 0.45),
                0.42 * smoothstep((x - 38.0) / 24.0))
    lit_depth = GEO[art]['lit'] * (0.6 + 0.7 * vnoise(x, 0, 2.4, 24))
    sun = 1 - smoothstep((d - lit_depth) / 1.4)
    if sun > 0:
        red = ramp('co_rock', 4.8 + 1.2 * tone + 0.8 * (fine - 0.5))
        gold = mix(ramp('co_rock', 6.4 + 1.0 * tone), '#FFB46A', 0.35)
        c = mix(c, mix(red, gold, w), sun)
    return c


def wall(im, art, w):
    for y in range(N):
        for x in range(N):
            c = stone(art, x, y, w)
            im[y, x] = arr(sky_colour(art, y) if c is None else c)


def cornice(im, art, w):
    """The snow along the rim: a rounded cornice lit by the sun, thicker in places, its underside in shade."""
    for x in range(N):
        top = rim(art, x + 0.5)
        th = 1.2 + 0.9 * vnoise(x, 0, 3.0, 71)
        for y in range(int(math.floor(top - th)), int(math.ceil(top + 0.6))):
            k = y + 0.5 - (top - th)
            if k < 0:
                continue
            c = warm_snow(0.35 + 0.45 * w) if k < 1.2 else ramp('co_snow', 6.4)
            put(im, x, y, c, min(1.0, k + 0.3))


# hand-drawn small spruce on the rim: d needles, n lit needles, s snow, t trunk
SPRUCE = {
    'a': ['...d..',
          '...d..',
          '..dd..',
          '..ddn.',
          '.sddd.',
          '..dddn',
          '.ddddd',
          'sdddd.',
          '...t..'],
    'b': ['..d..',
          '..d..',
          '.ddn.',
          '..dd.',
          '.sddd',
          '.ddd.',
          '..t..'],
    'c': ['..d..',
          '.dd..',
          '.ddn.',
          'sddd.',
          '.dddd',
          '..t..'],
}


def rim_spruce(im, art):
    legend = {'d': ramp('co_spruce', 1.6), 'n': ramp('co_spruce', 3.4), 's': ramp('co_snow', 8.2),
              't': ramp('co_spruce', 0.6)}
    for x, name in GEO[art]['spruce']:
        rows = SPRUCE[name]
        foot = int(rim(art, x + 2.5) - 0.6)
        y0 = foot - len(rows) + 1
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    put(im, x + i, y0 + j, legend[ch])


# ---- the frozen flows

ICE_SS = 3
_ICE = {}


def flow_shape(art, fl, fy):
    """A flow's centre and half-width at (sub-pixel) rows fy: wide at the top's notch, bulging in rolls down its
    length, spreading into an apron at the foot."""
    tcx, ttop, thw, bcx, bhw, sd = fl
    foot = np.vectorize(lambda xx: base(art, xx))(np.array([bcx]))[0] + 0.8
    t = np.clip((fy - ttop) / (foot - ttop), 0, 1)
    cx = tcx + (bcx - tcx) * t + 0.9 * np.sin(fy / 6.1 + sd) * np.sin(np.pi * t)
    hw = thw + (bhw - thw) * t ** 1.6
    hw = hw * (1 + 0.16 * np.sin(fy / 3.4 + sd * 1.7) + 0.10 * np.sin(fy / 1.9 + sd))
    hw = hw + 2.6 * smoothstep_arr((t - 0.86) / 0.14) * (bhw / 8.0)
    return cx, hw, t, ttop, foot


def smoothstep_arr(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


# the nearest flow, at the panel's left edge, lies deeper in the gorge's shade (by seed: ramp steps)
NEAR_SHADE = {3: -2.6}


def bumps(fl, art):
    """The lumps a flow is built of: (x, y, radius, stretch), packed down its length, bigger toward the foot and the
    near side, some drawn out downward into short fat drips."""
    tcx, ttop, thw, bcx, bhw, sd = fl
    rnd = random.Random(sd * 7 + (1 if art else 2))
    foot = base(art, bcx) + 1.0
    out = []
    y = ttop - 1.0
    while y < foot + 2:
        t = max(0.0, min(1.0, (y - ttop) / (foot - ttop)))
        hw = thw + (bhw - thw) * t ** 1.6
        r0 = 1.6 + 1.2 * t + 0.10 * hw
        x = tcx + (bcx - tcx) * t - hw - rnd.uniform(0.0, r0)
        while x < tcx + (bcx - tcx) * t + hw + r0:
            r = r0 * rnd.uniform(0.75, 1.3)
            out.append((x, y + rnd.uniform(-0.8, 0.8), r, rnd.choice((1.1, 1.3, 1.5, 1.9))))
            x += r * rnd.uniform(1.2, 1.7)
        y += r0 * rnd.uniform(1.1, 1.5)
    return out


def ice(art):
    """The ice in one version: its colour and coverage at each pixel, and how near each pixel is to ice (for the
    wet rock round it). Each flow is a broad pillar lit from the sky above and the left, built of lumps of unlike
    size, each lump a dome with a pale upper-left and a blue crease round its foot."""
    if art in _ICE:
        return _ICE[art]
    n = N * ICE_SS
    col = np.zeros((n, n, 3))
    cov = np.zeros((n, n))
    ys, xs = np.mgrid[0:n, 0:n]
    fx, fy = (xs + 0.5) / ICE_SS, (ys + 0.5) / ICE_SS
    keys = np.stack([np.array(rgb(c), float) for c in pk.paint_kit.RAMPS['co_ouray_flow']])
    nk = len(keys)
    vn = np.vectorize(lambda a, b, s, sd: pk.vnoise(a, b, s, sd))

    def tone(s):
        s = np.clip(s, 0.0, nk - 1.0)
        lo = np.floor(s).astype(int).clip(0, nk - 2)
        fr = (s - lo)[..., None]
        return keys[lo] * (1 - fr) + keys[lo + 1] * fr

    def lumps(fl, s, inside):
        best = np.full(fx.shape, 9.0)
        shade = np.zeros(fx.shape)
        for bx, by, r, st in bumps(fl, art):
            dx, dy = (fx - bx) / r, (fy - by) / (r * st)
            d = np.sqrt(dx * dx + dy * dy)
            near = d < best
            h = np.sqrt(np.clip(1 - d * d, 0, 1))
            lam = (-0.55 * dx - 0.75 * dy + 0.6 * h)
            shade = np.where(near, lam, shade)
            best = np.where(near, d, best)
        crease = smoothstep_arr((best - 0.78) / 0.3)
        return s + 3.4 * (shade - 0.2) - 2.0 * crease

    for fl in GEO[art]['flows']:
        cx, hw, t, top, foot = flow_shape(art, fl, fy)
        sd = fl[5]
        # each edge wanders on its own, so the slots of rock between the flows are irregular, never even wedges
        wl = 0.55 * (vn(fy, fy * 0 + sd * 3, 4.5, sd + 11) - 0.5)
        wr = 0.55 * (vn(fy, fy * 0 + sd * 3, 4.5, sd + 12) - 0.5)
        left = cx - hw * (1 + wl) - 0.6 * (vn(fy, 0 * fy, 1.5, sd) - 0.5)
        right = cx + hw * (1 + wr) + 0.6 * (vn(fy, 0 * fy, 1.5, sd + 1) - 0.5)
        u = 2 * (fx - left) / np.maximum(right - left, 0.6) - 1
        # the top: ice spilling from a notch, in rounded lumps, never flat
        topline = top + 1.6 * u ** 2 + 1.4 * (vn(fx, fx * 0 + sd, 1.4, sd + 1) - 0.5)
        inside = (np.abs(u) <= 1) & (fy >= topline) & (fy <= foot + 0.6)
        s = 4.3 + NEAR_SHADE.get(sd, 0.0) * (1.0 if art else 0.6) - 1.5 * u - 1.2 * u * u - 0.8 * t
        s -= 1.1 * np.clip(1 - (fy - top) / 14.0, 0, 1) ** 1.5       # in the shade under the cornice
        s = lumps(fl, s, inside)
        # a few big rolls across the flow: a bright bulge with a deep blue shadow under its overhang
        roll = (fy - top + 2.0 * vn(fx * 0.6, fy * 0.2, 3.0, sd + 8)) / (7.0 + 0.4 * sd % 3)
        ph = roll - np.floor(roll)
        s += (1.3 * smoothstep_arr((ph - 0.15) / 0.5) - 2.6 * smoothstep_arr((ph - 0.82) / 0.12)) * (0.4 + 0.8 * vn(
            fx, fy, 5.0, sd + 9))
        s += 0.5 * (vn(fx, fy, 1.6, sd + 7) - 0.5)
        c = tone(s)
        col[inside] = c[inside]
        cov[inside] = 1
    for x0, top, bot, hw0, sd in GEO[art]['smears']:
        t = np.clip((fy - top) / (bot - top), 0, 1)
        cx = x0 + 0.8 * np.sin(fy / 3.3 + sd)
        hw = hw0 * (0.5 + 0.7 * np.sin(np.pi * t) ** 0.7) * (1 + 0.3 * np.sin(fy / 1.7 + sd))
        u = (fx - cx) / np.maximum(hw, 0.3)
        inside = (np.abs(u) <= 1) & (fy >= top) & (fy <= bot)
        s = 4.4 - 1.4 * u + 0.8 * np.sin(fy / 1.8 + sd) - 0.6 * t
        c = tone(s)
        col[inside] = c[inside]
        cov[inside] = 1
    colour = col.reshape(N, ICE_SS, N, ICE_SS, 3).sum(axis=(1, 3))
    k = cov.reshape(N, ICE_SS, N, ICE_SS).sum(axis=(1, 3))
    colour = colour / np.maximum(k, 1)[..., None]
    cover = np.clip(k / ICE_SS ** 2 * 1.4, 0, 1)
    near = np.zeros((N, N))
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            near = np.maximum(near, np.roll(np.roll(cover, dy, 0), dx, 1) * (1 - 0.3 * max(abs(dx), abs(dy))))
    _ICE[art] = (colour, cover, near)
    return _ICE[art]


def flows(im, art):
    """The frozen flows, the dark wet rock round them, and a dark notch at each flow's source."""
    colour, cov, near = ice(art)
    for y in range(N):
        for x in range(N):
            if stone(art, x, y, 0) is None:
                continue
            wet = near[y, x] * (1 - cov[y, x])
            if wet > 0:
                dark = ramp('co_ouray_stone', 1.2 + 0.9 * vnoise(x, y, 2.5, 81))
                put(im, x, y, dark, 0.75 * wet)
    for y in range(N):
        for x in range(N):
            if cov[y, x] > 0 and y + 0.5 > rim(art, x + 0.5) - 0.6:
                put(im, x, y, colour[y, x], cov[y, x])


# ---- the frozen creek

def creek_edge(art, x):
    return interp(GEO[art]['creek'], x) + 0.8 * (vnoise(x, 0, 3.2, 91) - 0.5)


def creek(im, art):
    """The creek at the wall's foot: snow lying over the ice in soft drifts, blue in the hollows, warmer on their
    tops; a winding line of clear blue ice down its middle; aprons of ice where the flows meet it; snow-capped
    boulders."""
    colour, cov, _ = ice(art)
    for x in range(N):
        b = base(art, x + 0.5)
        ce = creek_edge(art, x + 0.5)
        for y in range(int(math.floor(b)), N):
            a = min(1.0, y + 1 - b)
            d = y + 0.5 - b
            drift = math.sin(x / 4.6 + 0.6 * math.sin(x / 2.1) + y * 0.4) * 0.5 + 0.5
            c = ramp('co_snow', 5.3 + 0.9 * smoothstep(d / 4.0) + 0.7 * (vnoise(x, y, 4, 92) - 0.5))
            c = mix(c, ramp('co_snow', 6.8), 0.3 * drift)
            if d < 1.0:
                c = mix(c, ramp('co_snow', 4.2), 0.55)                       # the wall's shadow at its foot
            # the clear ice: a winding band just below the line `creek`
            k = abs(y + 0.5 - ce)
            if k < 1.1:
                lane = ramp('co_ice', 3.4 + 0.8 * vnoise(x, y, 2.5, 93) + 1.2 * (y + 0.5 < ce))
                c = mix(c, lane, smoothstep((1.1 - k) / 0.6) * 0.9)
            if cov[y, x] > 0 and y < b + 2.5:
                c = mix(c, hexc(colour[y, x]), 0.85 * cov[y, x])                  # the flows' aprons
            put(im, x, y, c, a)
    for bx, by, w, h in GEO[art]['boulders']:
        boulder(im, bx, by, w, h)


def boulder(im, cx, foot, w, h):
    """A rounded dark boulder in the snow, lit on its left, a cushion of snow on its top."""
    for y in range(int(foot - h) - 1, int(foot) + 2):
        for x in range(int(cx - w) - 1, int(cx + w) + 2):
            dx, dy = (x + 0.5 - cx) / w, (y + 0.5 - foot) / h
            r = dx * dx + dy * dy
            if r > 1.0 or dy > 0.1:
                continue
            c = ramp('co_ouray_stone', 2.8 - 1.4 * dx - 0.6 * (1 + dy))
            if dy < -0.6 + 0.2 * dx + 0.1 * math.sin(x * 1.7):
                c = ramp('co_snow', 7.6 - 1.4 * max(0.0, dx))
            put(im, x, y, c, min(1.0, (1.0 - r) * 4))


# ---- the climbers

# Hand-drawn sprites, never rotated. H helmet, J jacket, j jacket's shaded side, P trousers, B boots, k a tool's steel
# head, a a tool's shaft. The leader faces the wall, seen from behind and a little from the left.
LEADER = {
    # paused: the left tool in above the left shoulder, the right tool in at the hip, legs apart on the ice
    'rest': ['..k....',
             '..J....',
             '..JHH..',
             '..JHh..',
             '...JJ..',
             '...JjJ.',
             '...PP.k',
             '..P..P.',
             '..B..B.'],
    # the right arm swung up and back, the tool behind the head
    'cock': ['..k...k',
             '..J..J.',
             '..JHHJ.',
             '..JHh..',
             '...JJ..',
             '...Jj..',
             '...PP..',
             '..P..P.',
             '..B..B.'],
    # the right tool struck in high: both tools in above the head
    'strike': ['..k.k..',
               '..J.J..',
               '..JHH..',
               '..JHh..',
               '...JJ..',
               '...Jj..',
               '...PP..',
               '..P..P.',
               '..B..B.'],
    # the right foot kicked in higher
    'kick': ['..k.k..',
             '..J.J..',
             '..JHH..',
             '..JHh..',
             '...JJ..',
             '...Jj..',
             '...PPP.',
             '..P..B.',
             '..B....'],
    # stepped up (drawn two rows higher): the right tool high, the left tool in at the hip
    'high': ['.....k.',
             '.....J.',
             '...HHJ.',
             '...HhJ.',
             '...JJ..',
             '..JjJ..',
             '.k.PP..',
             '...P..P',
             '...B..B'],
}
BELAYER = {
    # holding: the right hand forward on the rope at the waist
    'hold': ['..HH..',
             '..Hh..',
             '..JJ..',
             '..JJJ.',
             '..Jj..',
             '..PP..',
             '..P.P.',
             '.B..B.'],
    # feeding: the right arm lifted, pushing rope up to the climber
    'feed': ['..HH.J',
             '..HhJ.',
             '..JJ..',
             '..JJ..',
             '..Jj..',
             '..PP..',
             '..P.P.',
             '.B..B.'],
    # taking in: the right arm pulled down and back
    'take': ['..HH..',
             '..Hh..',
             '..JJ..',
             '..JJ..',
             '..JjJ.',
             '..PP.J',
             '..P.P.',
             '.B..B.'],
}
# where the rope ties in, relative to each sprite's top-left
LEADER_TIE = {'rest': (4, 6), 'cock': (4, 6), 'strike': (4, 6), 'kick': (4, 6), 'high': (4, 6)}
BELAYER_TIE = {'hold': (5, 3), 'feed': (6, 0), 'take': (5, 5)}
# where a tool strikes and chips fly from, relative to the resting stance (strike: the right tool's head)
STRIKE_AT = (4, 0)
KICK_AT = (5, 7)


def leader_legend():
    return {'H': '#F4EEE2', 'h': '#DCD2C8', 'J': ramp('co_ouray_red', 2.4), 'j': ramp('co_ouray_red', 1.3),
            'P': '#22203A', 'B': '#121020', 'k': '#2A2C38'}


def belayer_legend():
    return {'H': ramp('co_ouray_red', 2.4), 'h': ramp('co_ouray_red', 1.4), 'J': ramp('co_ouray_gold', 3.0),
            'j': ramp('co_ouray_gold', 2.0), 'P': '#22203A', 'B': '#121020'}


def stamp(im, rows, legend, x0, y0):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                put(im, x0 + i, y0 + j, legend[ch])


def leader_at(art, p):
    lx, ly = GEO[art]['leader']
    name = LEADER_SEQ[p]
    return name, lx, ly - LEADER_UP[p]


def belayer_at(art, p):
    bx, by = GEO[art]['belayer']
    return BELAYER_SEQ[p], bx, by


def rope_line(im, pts):
    """The rope through its points: 1 px, its tone a little lighter on the left of each segment."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for x, y in pk.line(x0, y0, x1, y1):
            put(im, x, y, ramp('co_ouray_rope', 2.4))


def climbers(im, art, p):
    name, lx, ly = leader_at(art, p)
    bname, bx, by = belayer_at(art, p)
    tx, ty = LEADER_TIE[name]
    btx, bty = BELAYER_TIE[bname]
    screws = GEO[art]['screws']
    pts = [(bx + btx, by + bty)] + list(screws) + [(lx + tx, ly + ty)]
    rope_line(im, pts)
    for sx, sy in screws:                                    # each screw: a small silver hanger on the rope
        put(im, sx - 1, sy, '#C8CCD8', 0.9)
    stamp(im, LEADER[name], leader_legend(), lx, ly)
    stamp(im, BELAYER[bname], belayer_legend(), bx, by)


# ---- ice chips

# each chip: (start dx, start dy from the strike point, dx a pose, dy a pose, which strike)
CHIPS = [(1, 0, 1.0, 0.6, 'tool'), (0, 1, -0.4, 1.4, 'tool'), (2, 1, 1.6, 1.2, 'tool'), (1, 2, 0.6, 2.0, 'tool'),
         (-1, 1, -1.2, 1.0, 'tool'), (0, 0, 0.8, 1.6, 'foot'), (1, 0, 1.4, 0.8, 'foot')]


def chips(im, art, p):
    """Ice chips spraying from the tool's strike (poses 8-11) and the kick (10-12): small pale flecks flying out and
    falling, each fading, none crossing the same pixel twice."""
    lx, ly = GEO[art]['leader']
    for sx, sy, vx, vy, src in CHIPS:
        start = 8 if src == 'tool' else 10
        age = p - start
        if not 0 <= age <= 3:
            continue
        ox, oy = (lx + STRIKE_AT[0], ly + STRIKE_AT[1]) if src == 'tool' else (lx + KICK_AT[0], ly + KICK_AT[1])
        x = ox + sx + vx * (age + 1)
        y = oy + sy + vy * (age + 1) + 0.35 * age * age
        a = [0.95, 0.85, 0.6, 0.35][age]
        put(im, int(round(x)), int(round(y)), ramp('co_ouray_flow', 8.6), a)


# ---- spindrift

SPIN_START, SPIN_STOP, SPIN_SPEED = 13, 18, 1.6      # the pour starts and stops spilling (poses), rows a pose


def spindrift(im, art, p):
    """A little spindrift pouring over the rim and down the wall: a soft white veil spilling from the cornice,
    narrow at the lip and widening as it falls. Its front runs down the rock while it spills, then its tail follows
    it down and it is gone, so each pixel brightens once and fades once a loop."""
    sx, top, bot = GEO[art]['spin']
    head = top + SPIN_SPEED * (p - SPIN_START + 1)
    tail = top + SPIN_SPEED * (p - SPIN_STOP)
    if head <= top or tail >= bot:
        return
    for y in range(int(top) - 1, int(bot) + 2):
        f = max(0.0, (y + 0.5 - top) / (bot - top))
        if f > 1.0:
            continue
        inside = smoothstep((head - y - 0.5) / 2.0) * smoothstep((y + 0.5 - tail) / 2.0)
        if inside <= 0:
            continue
        cx = sx + 1.4 * f + 0.4 * math.sin(y / 2.6)
        width = 1.0 + 1.3 * f
        body = (1.0 - 0.8 * f) * (0.82 + 0.18 * math.cos(y * 1.7 + sx))
        for x in range(int(cx - width) - 1, int(cx + width) + 2):
            if not 0 <= x < N or (not art and CALM[y, x] > 0):
                continue
            d = abs(x + 0.5 - cx) / width
            a = inside * body * (1 - smoothstep(d))
            if a > 0.06 and stone(art, x, y, 0) is not None:
                put(im, x, y, mix(ramp('co_snow', 9.8), ramp('co_ouray_flow', 7.4), 0.3 * f), round(a * 8) / 8)


# ---- one pose

_BACK = {}


def backdrop(art):
    """The still picture in the first light and in the warm light."""
    if art in _BACK:
        return _BACK[art]
    lights = []
    for w in (0.0, 1.0):
        im = np.zeros((N, N, 3))
        wall(im, art, w)
        flows(im, art)
        cornice(im, art, w)
        rim_spruce(im, art)
        creek(im, art)
        lights.append(im)
    _BACK[art] = lights
    return lights


def frame_at(p, art):
    first, warm = backdrop(art)
    g = glow(p)
    amt = np.full((N, N), g) if art else g * (1 - CALM)
    im = first + (warm - first) * amt[..., None]
    spindrift(im, art, p)
    climbers(im, art, p)
    chips(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'climb')


def ground_stops():
    """The face's ground behind the clock and the date, row by row down the middle column."""
    im = film(False)[0]
    return [(y, hexc(im[y, 32])) for y in range(0, 28)]


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'gorge sky': ground_stops()}, keep=keep)
    pk.finish(problems, code)
