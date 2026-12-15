"""garden-of-the-gods: Garden of the Gods, a design of the Colorado series.

The picture. A clear morning after a night's snowfall at the foot of the Front Range. Three great fins of red
sandstone, upended slabs worn into tall, thin, ragged-topped walls, rise from a snowy plain of juniper and scrub oak,
each at its own angle and depth. The great fin stands left of the middle, narrow, tall and leaning a little right, its
crest a sawtooth of unlike notches and pinnacles climbing to a high point near its right end; a second, thinner, lower
and a little farther off, stands to its right, leaning, its ragged crest falling the other way; a third, low and near,
fills the left edge. Each is seen nearly broadside: a lit face of brick red and salmon in large crag masses, the
upended beds showing as shallow grooves down from the crest, a few broken, nearly level bedding lines, fresh snow on
its ledges, along its top and drifted against its foot, and a narrow end face in deep maroon-violet shade on the
flank. Each fin is drawn upright and then leaned and narrowed toward its top. Behind them the massive snowy Pikes Peak
rises as one broad, rugged, flat-topped summit with a long shoulder to the left, its east face lit pink and cream by
the low sun, blue gullies right of its ribs, rock along two of them, snowy forest on its lower slopes and on the
foothills at its foot, under a deep high-altitude blue sky. In front a snowy path winds up between the fins past three
loose clumps of rounded, snow-dusted junipers and low red-brown scrub oak thickets with open snow between them, the
plain crossed by the fins' and the junipers' long blue shadows, the near foreground in the shadow of a rise behind the
viewer. Two bighorn sheep, small and in side profile, climb a snowy ledge slanting up across the great fin's lower
face. No people, no signs, no lettering.

Something alive. The low sun creeps down the great fin's face from its crest to its foot, and later draws back up. A
wisp of cloud lifts off the peak's summit and drifts away. Powder sifts off the great fin's top edge in the breeze and
drifts down. A small flock of three birds crosses in front of the fins. The two sheep step up their ledge in two short
climbs, one going round the great fin's far end as the other comes out from behind the near fin. Glints wink once each
on the fresh snow.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the top of the great fin in sun, its foot still in the cool
first light, one sheep on the ledge. The light creeps down (LIGHT), the wisp lifts (WISP), the powder sifts (POWDER),
the birds cross (BIRDS), the sheep climb (SHEEP_STEPS), the glints wink (GLINTS); then everything is as in frame 0,
the second sheep standing where the first stood. The birds and the sheep are fixed hand-drawn sprites, never rotated.

The Colorado series' ramps and helpers (co_sky, co_alpenglow, co_snow, co_rock, co_spruce, co_ice, warm_snow(),
sun_snow()) and its text pair are the opener's (maroon_bells_snow.py). This picture adds co_redrock_sun (brick red,
salmon and rust in sunlight), co_redrock_shade (deep maroon-violet in shade), co_redrock_oak (scrub oak),
co_redrock_juniper and co_redrock_sheep. The fins, the plain and its bushes are drawn in art-space and placed in each
version through LAND; the peak and its foothills through PEAK.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. The peak's
summit and the great fin's top stand still below them; every change eases to nothing at x 8-56 above row 31 (CALM),
so the light creeps only on the fin's lower face, the birds cross below row 31, and the wisp is left out.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'garden-of-the-gods'
FRAMES, SPEED = 48, 200
META = {"title": "Garden of the Gods", "category": "nature",
        "description": "Tall fins of red sandstone stand in fresh snow beneath a bright, snowy Pikes Peak, bighorn "
                       "sheep climbing a ledge on a clear morning. #colorado #redrocks #pixelart"}
# the series' pair: a warm white clock and an alpenglow-pink date
TEXT = ('#FFFAF0', '#FFC4D6')

# ---- the Colorado series' light: deep high-altitude blue, pink alpenglow on snow, warm maroon and red rock

pk.register_ramps({
    # the high-altitude sky: deep navy-blue overhead, saturated cobalt, a clear pale blue at the horizon
    'co_sky': pk.make_ramp(['#061A5A', '#0C2A80', '#1640A4', '#2458C0', '#4078D2', '#74A2E2', '#B4D2F2',
                            '#E2F0FC']),
    # first and last light on snow and rock: deep rose, pink, coral-peach, pale gold
    'co_alpenglow': pk.make_ramp(['#4A1838', '#8C2E58', '#CC5274', '#F08294', '#FFAAA8', '#FFCCB8', '#FFE6CC',
                                  '#FFF6E4']),
    # snow out of the sun: deep blue shadow, clear blue, ice blue, a cool white
    'co_snow': pk.make_ramp(['#0E1E5E', '#1C3486', '#2E50AA', '#4C72C6', '#7C9ADC', '#AEC4EC', '#D8E4F6',
                             '#F6FAFF']),
    # maroon and red rock: near-black plum, maroon, brick, warm red-orange
    'co_rock': pk.make_ramp(['#1A0A1C', '#341024', '#561A2E', '#7A2834', '#A0383A', '#C4543E', '#E07A50',
                             '#F4A672']),
    # Engelmann spruce: near-black blue-green, deep green, a cool lit green
    'co_spruce': pk.make_ramp(['#030D14', '#071A20', '#0C2828', '#143830', '#1E4A3A', '#2E6046', '#467A56']),
    # lake and waterfall ice: deep blue, turquoise-blue, pale aqua
    'co_ice': pk.make_ramp(['#0A2A64', '#14488C', '#2270AE', '#3E9CC8', '#7ECAE0', '#C4ECF2', '#EEFCFC']),
})

# ---- this picture's materials

pk.register_ramps({
    # red sandstone in sunlight: deep brick, brick red, rust, salmon, a pale apricot on the brightest edges
    'co_redrock_sun': pk.make_ramp(['#3C1424', '#621E2A', '#88302E', '#AA4232', '#C45638', '#D86E44', '#E68A58',
                                    '#F2A676', '#FAC49A']),
    # red sandstone in shade: near-black violet, deep maroon-violet, plum, a dusty rose-mauve
    'co_redrock_shade': pk.make_ramp(['#120A1E', '#20102C', '#321838', '#462244', '#5A2C4E', '#70385A',
                                      '#884866']),
    # scrub oak holding its dry leaves: dark plum-brown, red-brown, a lit rust
    'co_redrock_oak': pk.make_ramp(['#22101A', '#3E1A20', '#5C2824', '#7A3A2C', '#965034', '#AE6A40']),
    # juniper: near-black green, deep blue-green, a dusty lit green
    'co_redrock_juniper': pk.make_ramp(['#06120E', '#0C2018', '#143022', '#1E422C', '#2C5636', '#426C44']),
    # bighorn sheep: dark brown, grey-brown coat, a buff horn, a cream rump and muzzle
    'co_redrock_sheep': pk.make_ramp(['#2A1C1C', '#4A3630', '#6A5248', '#8C7262', '#AE9580', '#D2BCA2',
                                      '#F2E8D8']),
})


def ramp(name, step):
    return pk.shade(name, step)


def vnoise(x, y, scale=4.0, seed=0):
    """The kit's value noise, with a scale that may differ across and down: (sx, sy)."""
    if isinstance(scale, tuple):
        return pk.vnoise(x / scale[0], y / scale[1], 1.0, seed)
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
    """Snow in the sun, t 0..1: a cool white, through alpenglow pink, to a peach-gold cream. Mixed along the series'
    own ramps, so it never passes through olive or grey."""
    if t < 0.5:
        return mix(ramp('co_snow', 9.2), ramp('co_alpenglow', 6.6), t * 2)
    return mix(ramp('co_alpenglow', 6.6), ramp('co_alpenglow', 8.6), (t - 0.5) * 2)


def sun_snow(t):
    """Sunlit snow on the ground, t 0..1: from the blue at a shadow's edge, through lilac-pink, to a warm cream."""
    if t < 0.5:
        return mix(ramp('co_snow', 6.0), mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), t * 2)
    return mix(mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), ramp('co_alpenglow', 8.2), (t - 0.5) * 2)


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 8-56, rows 0-30), easing to 0 over 3 px around it."""
    dx = max(0.0, 8 - x, x - 56)
    dy = max(0.0, y - 30)
    return 1 - smoothstep(math.hypot(dx, dy) / 3.0)


CALM = np.array([[calm_zone(x + 0.5, y + 0.5) if not (8 <= x <= 56 and y <= 30) else 1.0 for x in range(N)]
                 for y in range(N)])

# ---- the story, by pose (32 a loop)

LIGHT = ((3, 15), (21, 30))        # the sun creeps down the great fin, holds, and draws back up
WISP = ((5, 12), (18, 26))         # a wisp of cloud lifts off the summit and drifts away
POWDER = ((8, 12), (14, 20))       # powder sifts off the great fin's top edge
BIRDS = 11                         # the first pose of the flock's crossing
SHEEP_STEPS = (3, 4, 5, 6, 7, 8, 9, 15, 16, 17, 18, 19, 20, 21)   # the poses at which the sheep step up their ledge
GLINTS = {True: [(52, 58, 7), (14, 61, 12), (44, 50, 17), (23, 55, 22), (58, 62, 26), (6, 59, 9)],
          False: [(51, 59, 7), (16, 62, 12), (44, 55, 17), (24, 60, 22), (58, 62, 26), (36, 63, 9)]}


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


# ---- placements: art-space (the art version's own pixels) into each version

# the land (fins, plain, path, bushes): px = ox + xa * sx, py = base - (ART_BASE - ya) * sy
ART_BASE = 50.0
LAND = {True: dict(ox=0.0, sx=1.0, sy=1.0, base=50.0), False: dict(ox=5.0, sx=0.80, sy=0.74, base=60.0)}
# the peak and its foothills, placed on their own
PEAK = {True: dict(ox=0.0, sx=1.0, sy=1.0, base=40.0), False: dict(ox=12.3, sx=0.82, sy=0.80, base=50.6)}
PEAK_BASE = 40.0


def to_px(pl, xa, ya, ref):
    return pl['ox'] + xa * pl['sx'], pl['base'] - (ref - ya) * pl['sy']


def to_art(pl, x, y, ref):
    return (x - pl['ox']) / pl['sx'], ref - (pl['base'] - y) / pl['sy']


# ---- sky

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead, saturated cobalt behind the text, paling to a clear blue low
    behind the peak."""
    return [(0, ramp('co_sky', 1.2)), (10, ramp('co_sky', 1.9)), (20, ramp('co_sky', 2.6)),
            (26, ramp('co_sky', 3.0)), (32, ramp('co_sky', 3.8)), (38, ramp('co_sky', 4.8)),
            (44, ramp('co_sky', 5.6)), (63, ramp('co_sky', 5.6))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))


# ---- Pikes Peak: one broad rugged mass, drawn in art-space and placed in each version

# its skyline, left to right: a long ridge climbing from the left, a broad summit with a notch, and a shorter ridge
# falling in steps to the right
PEAK_CREST = [(-24, 27.0), (-10, 23.0), (-4, 21.0), (0, 20.6), (3, 21.4), (6, 22.8), (9, 23.4), (12, 23.0),
              (17, 22.6), (22, 21.0), (26, 20.2),
              (29, 18.0), (32, 16.6), (34.5, 14.4), (37, 13.0), (39, 11.4), (41, 10.6), (43, 9.8), (45, 9.4),
              (47, 9.6), (48.5, 10.6), (49.5, 10.4), (51, 11.4), (53, 13.4), (55, 14.2), (57, 16.2), (59, 17.0),
              (62, 19.2), (66, 21.0), (72, 23.0), (90, 25.0)]
SUMMIT = (46.0, 9.4)
# its ribs, each running down from a point on the skyline toward us and fanning out: (top x, top row, bottom x).
# Left of a rib the slope faces the low morning sun; just right of it lies a blue gully.
RIBS = [(0.0, 20.6, -6.0), (17.0, 22.6, 9.0), (29.0, 18.0, 20.0), (39.0, 11.4, 31.0), (46.0, 9.4, 45.0),
        (51.0, 11.4, 59.0),
        (59.0, 17.0, 70.0)]


def interp(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[0][1] if x < pts[0][0] else pts[-1][1]


def peak_crest(xa):
    rag = min(1.0, abs(xa - SUMMIT[0]) / 5.0)
    return interp(PEAK_CREST, xa) + rag * 0.9 * (vnoise(xa, 3, 1.4, 12) - 0.5)


def rib_x(i, ya):
    tx, ty, bx = RIBS[i]
    t = (ya - ty) / (PEAK_BASE - ty)
    return tx + (bx - tx) * t + 0.8 * (vnoise(ya, i, 3.0, 21 + i) - 0.5) * min(1.0, (ya - ty) / 4)


def peak_at(xa, ya):
    """Pikes Peak at an art-space point: None in the sky, else its colour. Snow lit cream and pink on the faces toward
    the low sun, a blue gully just right of each rib, rock showing along the ribs high up, the snow hazed a little
    toward the sky with distance, and forest on the lower slopes."""
    top = peak_crest(xa)
    if ya < top:
        return None
    lit = 1.0
    rock = 0.0
    for i, (tx, ty, bx) in enumerate(RIBS):
        if ya < ty:
            continue
        d = xa - rib_x(i, ya)
        t = (ya - ty) / (PEAK_BASE - ty)
        w = 1.4 + 2.6 * t
        if 0 <= d < w:
            fade = 1 - smoothstep((ya - ty - 10) / 8)          # the gullies shallow out down the slope
            lit = min(lit, 1 - 0.75 * fade * (1 - smoothstep((d - w + 1.2) / 1.2)))
        if i in (2, 5):
            # rock shows along two ribs' crests high up, each in one unbroken streak thinning downward
            ln = 5 + 6 * noise(i, 0, 40)
            w = 0.7 * (1 - smoothstep((ya - ty) / ln))
            rock = max(rock, smoothstep((w - abs(d + 0.4)) / 0.4 + 0.5))
    # the summit's right face turned a little from the sun
    if xa > SUMMIT[0]:
        lit *= 1 - 0.5 * smoothstep((xa - SUMMIT[0] - 1) / 5)
    tone = vnoise(xa, ya, 5.0, 47) - 0.5
    up = 1 - smoothstep((ya - 11) / 22)
    snow_lit = mix(warm_snow(0.35 + 0.25 * tone), ramp('co_alpenglow', 6.4), 0.3 * up)
    snow_lit = mix(snow_lit, ramp('co_alpenglow', 5.0), 0.3)
    snow_shade = ramp('co_snow', 5.2 + 0.6 * tone)
    c = mix(snow_shade, snow_lit, lit)
    if rock > 0:
        rk = mix(ramp('co_rock', 3.0 + 1.2 * lit + tone), ramp('co_snow', 4.0), 0.35)
        c = mix(c, rk, 0.85 * rock)
    # forest on the lower slopes, climbing in fingers
    forest = smoothstep((ya - 29.0 + 0.12 * max(0.0, 28 - xa) - 3.5 * vnoise(xa * 0.8, 0, 2.5, 48)) / 1.5)
    if forest > 0:
        tree = mix(ramp('co_redrock_juniper', 2.4 + 1.0 * lit + 0.8 * tone), ramp('co_snow', 4.4), 0.3)
        if vnoise(xa, ya, (1.4, 1.0), 49) > 0.55:
            tree = mix(tree, snow_lit, 0.55)
        c = mix(c, tree, forest)
    return mix(c, ramp('co_sky', 5.6), 0.12)


FOOT_CREST = [(-30, 32.0), (-10, 34.0), (0, 35.0), (12, 35.8), (20, 35.2), (30, 35.6), (40, 34.8), (48, 34.6),
              (54, 33.2), (60, 31.6), (66, 30.4), (90, 29.0)]


def foothill_at(xa, ya):
    """The forested foothills at the peak's foot: a low ridge of rounded pinyon and juniper crowns, dark green with
    snow lying between and on them, a little hazed with distance."""
    crowns = 0.9 * abs(math.sin(xa * 0.9 + 0.6 * vnoise(xa, 3, 3.0, 55)))
    top = interp(FOOT_CREST, xa) + 0.6 * (vnoise(xa, 0, 1.5, 51) - 0.5) + crowns
    if ya < top:
        return None
    d = ya - top
    c = ramp('co_redrock_juniper', 3.0 + 1.0 * (vnoise(xa, ya, 2.0, 52) - 0.5) - 0.5 * min(1.0, d / 4))
    if vnoise(xa, ya, (1.6, 1.0), 53) > 0.55:
        c = mix(c, sun_snow(0.45), 0.7)
    return mix(c, ramp('co_snow', 4.0), 0.18)


SS = 3


def sample_layer(art, pl, ref, fn):
    """Sample an art-space function fn(xa, ya) -> colour or None through a placement, 3x3 per pixel: colour and
    coverage."""
    col, cov = np.zeros((N, N, 3)), np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            acc, hit = np.zeros(3), 0
            for j in range(SS):
                for i in range(SS):
                    xa, ya = to_art(pl, x + (i + 0.5) / SS, y + (j + 0.5) / SS, ref)
                    c = fn(xa, ya)
                    if c is None:
                        continue
                    hit += 1
                    acc += arr(c)
            if hit:
                col[y, x] = acc / hit
                cov[y, x] = hit / SS / SS
    return col, cov


# ---- the fins of red sandstone, drawn in art-space and placed in each version

# each fin: its ragged top's points left to right, the column where its lit face meets its shaded end face (the arete),
# its foot's row, the tilt of its bedding, its seed and how hazed it is with distance. The lit face looks toward the
# viewer and the low sun; the end face, right of the arete, is in shade.
FINS = {
    'B': dict(top=[(42.0, 46.0), (42.1, 22.4), (42.8, 21.6), (43.8, 22.4), (44.4, 24.2), (45.2, 23.6), (46.4, 25.4),
                   (47.2, 27.8), (48.0, 27.2), (49.4, 29.6), (50.4, 32.6), (51.0, 32.2), (51.8, 35.4), (52.0, 46.0)],
              arete=(49.6, 50.4), foot=46.5, dip=0.10, seed=310, haze=0.08, lean=0.10, taper=0.15,
              grooves=[(44.2, 10.0), (47.2, 14.0), (50.0, 8.0)]),
    'A': dict(top=[(13.0, 50.0), (13.2, 36.0), (13.8, 32.0), (15.0, 29.4), (16.6, 27.8), (17.2, 28.6), (17.8, 25.0),
                   (18.4, 21.0), (19.2, 19.6), (20.2, 19.2), (20.8, 20.4), (21.4, 17.0), (22.0, 13.4), (22.6, 12.2),
                   (23.2, 12.8), (23.6, 8.0), (24.6, 5.4), (26.0, 4.8),
                   (27.0, 6.4), (27.6, 10.0), (28.0, 16.0), (28.2, 30.0), (28.4, 50.0)],
              arete=(25.6, 26.0), foot=50.5, dip=-0.10, seed=320, haze=0.0, lean=0.08, taper=0.12,
              grooves=[(15.4, 14.0), (20.6, 22.0), (22.9, 10.0)],
              bulges=[(34.0, 1.3, 3.0), (41.5, -0.8, 2.0)]),
    'C': dict(top=[(-30.0, 24.0), (-8.0, 27.4), (-5.0, 28.6), (-2.6, 29.6), (0.0, 29.8), (1.4, 30.6), (3.0, 30.4),
                   (4.4, 31.2), (6.0, 31.6), (7.6, 32.4), (9.4, 33.0), (10.2, 33.4), (10.6, 36.6), (11.8, 37.2),
                   (12.2, 42.0), (12.6, 50.0), (13.0, 60.0)],
              arete=(10.0, 11.0), foot=60.0, dip=0.0, seed=330, haze=0.0, lean=0.0, taper=0.0,
              grooves=[(-6.4, 8.0), (-2.4, 12.0), (2.2, 6.0), (5.8, 10.0), (8.2, 7.0)]),
}


def fin_centre(k):
    xs = [p[0] for p in FINS[k]['top']]
    return (xs[0] + xs[-1]) / 2


def to_local(k, xa, ya):
    """A fin is drawn upright in its own frame (its top, arete and grooves are in that frame's columns) and then
    leaned and narrowed toward its top: the art-space column xa at row ya in the fin's own frame."""
    f = FINS[k]
    h = max(0.0, f['foot'] - ya)
    c = fin_centre(k)
    return c + (xa - c - f['lean'] * h) / (1 - f['taper'] * h / 40)


def from_local(k, xl, ya):
    f = FINS[k]
    h = max(0.0, f['foot'] - ya)
    c = fin_centre(k)
    return c + f['lean'] * h + (xl - c) * (1 - f['taper'] * h / 40)


# On the face the near fin is only a low, straight, slanting wall running off the left edge.
FACE_FINS = {'C': dict(FINS['C'], top=[(-30.0, 40.0), (-6.0, 44.0), (4.0, 47.0), (7.4, 48.0), (7.8, 50.0),
                                       (8.2, 60.0)])}
FIN_ORDER = ('B', 'A', 'C')         # back to front


def _beds(seed):
    """A fin's bedding planes: (row, thickness, length of its pieces, how broken, has a snowy ledge, seed)."""
    rnd = random.Random(seed)
    out, s = [], 8.0
    while s < 62:
        out.append((s, rnd.uniform(0.5, 1.0), rnd.uniform(3.0, 7.0), rnd.uniform(0.4, 0.6), rnd.random() < 0.6,
                    rnd.randint(0, 999)))
        s += rnd.uniform(4.5, 8.5)
    return out


BEDS = {k: _beds(f['seed']) for k, f in FINS.items()}


def fin_top(k, xa):
    f = FINS[k]
    xs = [p[0] for p in f['top']]
    if not xs[0] <= xa <= xs[-1]:
        return None
    # a little raggedness along the crest, fading toward the fin's sheer ends
    ends = smoothstep((xa - xs[0] - 1.0) / 2.0) * smoothstep((xs[-1] - xa - 1.5) / 2.0)
    notch = sum(0.9 * max(0.0, 1 - abs(xa - gx) / 0.9) for gx, _ in f['grooves'])
    return interp(f['top'], xa) + ends * 0.9 * (vnoise(xa, 0, 1.6, f['seed']) - 0.5) + notch


def crag(k, xa, ya):
    """The crag masses of a fin's lit face: soft noise cut into four tones, so the face breaks into a few large
    blocks of unlike shape and brightness, each a little lighter on its upper left edge."""
    sd = FINS[k]['seed']
    def field(u, v):
        # large crags, and the upended beds showing as soft streaks running up the face
        return (vnoise(u, v, (5.0, 3.4), sd + 2) + 0.45 * vnoise(u, v, (2.4, 1.8), sd + 3)
                + 0.5 * vnoise(u, v, (1.3, 7.0), sd + 6))
    n = field(xa, ya)
    q = math.floor(n * 2.4)
    rim = 1.0 if math.floor(field(xa - 0.9, ya - 0.9) * 2.4) < q else 0.0
    return q / 2.4 - 0.75 + 0.3 * (n * 2.4 - q - 0.5), rim


def fin_at(k, xa, ya):
    """One fin at an art-space point: None off it, else (pre colour, lit colour, is the lit face). The lit face is
    brick red and salmon in large crag masses with a few broken, nearly level bedding lines, fresh snow on some ledges
    and along its ragged top; the end face right of the arete is deep maroon-violet with a little blue snow."""
    f = FINS[k]
    xa = to_local(k, xa, ya)
    top = fin_top(k, xa)
    if top is None or ya < top or ya > f['foot']:
        return None
    # the sheer ends are not ruled lines: they bulge and step a little, row by row
    x_left, x_right = f['top'][0][0], f['top'][-1][0]
    x_left -= sum(dx * max(0.0, 1 - ((ya - by) / bh) ** 2) for by, dx, bh in f.get('bulges', ()))
    if xa < x_left + 1.3 * vnoise(ya, 0, 3.0, f['seed'] + 11) or \
            xa > x_right - 1.3 * vnoise(ya, 1, 3.0, f['seed'] + 12):
        return None
    a0, a1 = f['arete']
    t = (ya - top) / max(1.0, f['foot'] - top)
    arete = a0 + (a1 - a0) * min(1.0, max(0.0, (ya - 8) / 40)) + 0.5 * (vnoise(ya, 1, 3.0, f['seed'] + 1) - 0.5)
    front = xa < arete
    sd = f['seed']
    tone, rim = crag(k, xa, ya)
    # the upended beds: shallow grooves running down from the crest, each with the shade on its left wall and a lit
    # rim on its right, fading out at its own depth
    for gx, ln in f['grooves']:
        gtop = interp(f['top'], gx)
        g = 1 - smoothstep((ya - gtop) / ln)
        if g <= 0:
            continue
        dx = xa - (gx + 0.04 * (ya - gtop) + 0.4 * (vnoise(ya, gx, 3.0, sd + 7) - 0.5))
        if -1.0 <= dx < 0.0:
            tone -= 1.1 * g
        elif 0.0 <= dx < 0.8:
            rim = max(rim, g)
    d = ya - top
    # fresh snow lies thick on the crest's gentle parts and not at all on its steep ones
    steep = abs(fin_top(k, xa + 0.6) - fin_top(k, xa - 0.6)) / 1.2 if fin_top(k, xa + 0.6) is not None and \
        fin_top(k, xa - 0.6) is not None else 9.0
    cap = (0.7 + 1.1 * vnoise(xa, 0, 2.0, sd + 4)) * (1 - smoothstep((steep - 1.2) / 1.4))
    snow = smoothstep((cap - d) / 0.4 + 0.5)
    crest = smoothstep((2.6 - d) / 0.8) * (1 - snow)       # the sunlit rim just under the crest's snow
    dark = 0.0
    s = ya - f['dip'] * (xa - 20)
    for row, th, ln, thr, ledge, bs in BEDS[k]:
        off = s - row + 0.5 * (vnoise(xa, bs, 6.0, bs) - 0.5)
        if abs(off) > 2.5:
            continue
        on = smoothstep((vnoise(xa, bs, ln, bs + 1) - thr) / 0.06)
        dark = max(dark, on * smoothstep((th / 2 - abs(off)) / 0.3 + 0.5))
        if ledge and front:
            # snow lies on the ledge just above the bedding line, in a streak tapering at both ends
            piece = vnoise(xa, bs, 4.0, bs + 2)
            w = 0.9 * smoothstep((piece - 0.5) / 0.12) * on
            snow = max(snow, smoothstep((w / 2 - abs(off + 0.9)) / 0.3 + 0.5))
    # snow drifted against the fin's foot in uneven banks
    drift = 1.4 + 3.2 * vnoise(xa, 0, 3.5, sd + 5) ** 1.5
    foot = smoothstep((ya - f['foot'] + drift) / 0.7)
    snow = max(snow, foot)
    if front:
        up = 1 - t
        left = f['top'][0][0]
        across = (xa - left) / max(1.0, arete - left)            # the face turns a little from the sun toward its end
        st = 5.3 + 2.2 * tone + 0.5 * up - 1.6 * dark + 1.3 * rim + 1.2 * crest - 1.4 * across ** 2
        lit_rock = ramp('co_redrock_sun', st)
        pre_rock = mix(ramp('co_redrock_sun', st - 1.3), ramp('co_redrock_shade', 5.8 + tone), 0.3)
        lit_snow = warm_snow(0.55 + 0.25 * tone)
        pre_snow = mix(ramp('co_snow', 7.0 + 0.4 * tone), ramp('co_alpenglow', 5.6), 0.35)
        lit = mix(lit_rock, lit_snow, snow)
        pre = mix(pre_rock, pre_snow, snow)
    else:
        # the shaded flank: maroon-violet, lighter high up where it stands against the deep sky
        rock = ramp('co_redrock_shade', 4.4 + 1.0 * tone - 0.8 * dark + 1.6 * (1 - t) ** 2)
        sn = ramp('co_snow', 5.4 + 0.4 * tone)
        lit = pre = mix(rock, sn, 0.9 * snow)
    if f['haze']:
        h = ramp('co_sky', 5.0)
        lit, pre = mix(lit, h, f['haze']), mix(pre, h, f['haze'])
    return pre, lit, front


def fins_layer(art):
    """Every fin in one version, back to front: the first light's and the full sun's images, coverage, how much of
    each pixel the great fin owns, its art-space row there, and the mask of the great fin's lit face where nothing
    stands in front of it (where the sheep may show)."""
    saved = dict(FINS)
    if not art:
        FINS.update(FACE_FINS)
    try:
        return _fins_layer(art)
    finally:
        FINS.update(saved)


def _fins_layer(art):
    pl = LAND[art]
    pre, lit = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    cov, share_a, ya_img, face_a = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            pa, la, ca = np.zeros(3), np.zeros(3), 0.0
            hit_a, fc, yas = 0, 0, 0.0
            for j in range(SS):
                for i in range(SS):
                    xa, ya = to_art(pl, x + (i + 0.5) / SS, y + (j + 0.5) / SS, ART_BASE)
                    got = None
                    for k in reversed(FIN_ORDER):
                        r = fin_at(k, xa, ya)
                        if r is not None:
                            got = (k, r)
                            break
                    if got is None:
                        continue
                    k, (p, l, front) = got
                    pa += arr(p)
                    la += arr(l)
                    ca += 1
                    if k == 'A':
                        hit_a += 1
                        yas += ya
                    if k == 'A' and front:
                        fc += 1
            if ca:
                pre[y, x], lit[y, x] = pa / ca, la / ca
                cov[y, x] = ca / SS / SS
                share_a[y, x] = hit_a / ca
                ya_img[y, x] = yas / hit_a if hit_a else 0.0
                face_a[y, x] = fc / SS / SS
    return pre, lit, cov, share_a, ya_img, face_a


_FINS = {}


def fins(art):
    if art not in _FINS:
        _FINS[art] = fins_layer(art)
    return _FINS[art]


def light_line(p):
    """How far down the great fin the sun has crept (art-space row) at pose p, in steps of a sixteenth."""
    g = round(env(p, LIGHT) * 16) / 16
    return 30.0 + 24.0 * g


def sun_amount(art, line):
    """How much of the full sun each pixel of the great fin has when the light has crept down to art-space row
    `line`: a ragged edge 3 px soft, lower on the left where the low sun comes from."""
    _, _, _, _, ya, _ = fins(art)
    xa = (np.arange(N)[None, :] + 0.5 - LAND[art]['ox']) / LAND[art]['sx']
    edge = line + 0.15 * (20 - xa) + 2.0 * (np.vectorize(lambda u: vnoise(u, 0, 4.0, 91))(xa) - 0.5)
    amt = 1 - np.clip((ya - edge) / 3.0 + 0.5, 0, 1)
    return amt * amt * (3 - 2 * amt)


def paint_fins(im, art, p):
    """The fins at pose p: the near and far fins in full sun; the great fin lit down to the light's line and in the
    cool first light below it. On the face the light holds frame 0's where nothing may change (CALM)."""
    pre, lit, cov, share, _, _ = fins(art)
    sun = 1 - share * (1 - sun_amount(art, light_line(p)))
    if not art:
        first = 1 - share * (1 - sun_amount(art, light_line(0)))
        sun = sun + (first - sun) * CALM
    col = pre + (lit - pre) * sun[..., None]
    im += (col - im) * cov[..., None]


# ---- the snowy plain, the path and the bushes

HORIZON = 41.5          # art-space row where the plain meets the foothills
# the plain's snow, sun_snow() from far to near, in each version (the art version's plain is larger)
PLAIN_LIGHT = {True: (0.08, 0.30), False: (0.66, 0.34)}
# the top row of the near foreground's shadow
NEAR_SHADE = {True: 57.5, False: 61.0}
# long shadows across the near plain, in each version's own pixels: (foot, tip, half-width at the foot, seed)
LONG_SHADOWS = {True: [((-6.0, 66.0), (44.0, 57.0), 3.4, 621), ((30.0, 70.0), (66.0, 62.5), 2.6, 622)],
                False: [((-4.0, 66.0), (40.0, 60.0), 2.0, 621)]}
# the path, from the bottom edge winding up to the gap between the great fin and the far one: art-space points
PATH = [(27.0, 66.0), (30.0, 61.5), (34.5, 58.0), (33.0, 54.5), (34.0, 51.5), (35.6, 48.6), (36.2, 46.4)]


def path_point(s):
    pts = PATH
    seg = s * (len(pts) - 1)
    i = min(len(pts) - 2, int(seg))
    u = seg - i
    (ax, ay), (bx, by) = pts[i], pts[i + 1]
    p0, p3 = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 2)]
    out = []
    for a0, a1, a2, a3 in ((p0[0], ax, bx, p3[0]), (p0[1], ay, by, p3[1])):
        out.append(0.5 * ((2 * a1) + (-a0 + a2) * u + (2 * a0 - 5 * a1 + 4 * a2 - a3) * u * u
                          + (-a0 + 3 * a1 - 3 * a2 + a3) * u ** 3))
    return out


def path_field(art):
    """How much each pixel is path, 0..1: a band along PATH, about 5 px wide at the bottom, narrowing to 1 far off."""
    pl = LAND[art]
    out = np.zeros((N, N))
    pts = [path_point(i / 400) for i in range(401)]
    for y in range(N):
        for x in range(N):
            xa, ya = to_art(pl, x + 0.5, y + 0.5, ART_BASE)
            best = None
            for (px, py) in pts:
                d = math.hypot(xa - px, (ya - py) * 1.6)
                if best is None or d < best[0]:
                    best = (d, py)
            d, py = best
            half = 0.6 + 2.2 * smoothstep((py - 46) / 18)
            out[y, x] = smoothstep((half - d) / 0.7 + 0.5)
    return out


def plain(im, art):
    """The snowy plain: sunlit snow, bluer and paler far off and warmer near, a blue shadow trailing right from each
    fin's foot, and the path trodden into it, a little bluer, with a lit bank on its far side."""
    pl = LAND[art]
    path = path_field(art)
    for y in range(N):
        for x in range(N):
            xa, ya = to_art(pl, x + 0.5, y + 0.5, ART_BASE)
            if ya < HORIZON:
                continue
            u = smoothstep((ya - HORIZON) / 22)
            c = sun_snow(PLAIN_LIGHT[art][0] + PLAIN_LIGHT[art][1] * u + 0.08 * (vnoise(xa, ya * 2, 8.0, 601) - 0.5))
            sh = 0.0
            for k, f in FINS.items():
                ex = f['top'][-1][0]
                dy = f['foot'] - ya
                if -1.0 < dy < 3.5 and xa > ex - 2:
                    ln = 9.0 if k != 'C' else 6.0
                    along = (xa - ex + 2) / ln
                    sh = max(sh, (1 - smoothstep(along)) * smoothstep((1.6 - abs(dy - 0.8)) / 1.2 + 0.4))
            # the near fin's long shadow, cast back and to the right across the plain by the low sun
            if 12.0 < xa < 34.0:
                y0 = 49.4 + 0.12 * (xa - 12) + 1.0 * (vnoise(xa, 0, 3.0, 611) - 0.5)
                y1 = 61.0 - 0.36 * (xa - 12) + 1.2 * (vnoise(xa, 1, 3.0, 612) - 0.5)
                sh = max(sh, smoothstep((ya - y0) / 1.2) * smoothstep((y1 - ya) / 1.2))
            # the far fin's long shadow, cast back and to the right toward the panel's edge
            if xa > 52.0:
                y0 = 44.0 + 0.10 * (xa - 52) + 0.8 * (vnoise(xa, 2, 3.0, 614) - 0.5)
                y1 = 52.5 - 0.22 * (xa - 52) + 1.0 * (vnoise(xa, 3, 3.0, 615) - 0.5)
                sh = max(sh, smoothstep((ya - y0) / 1.2) * smoothstep((y1 - ya) / 1.2))
            # far off, the plain lies in the long shadows the fins cast back from the low sun
            far = smoothstep((HORIZON + 4.5 + 1.5 * (vnoise(xa, 0, 4.0, 613) - 0.5) - ya) / 1.5)
            sh = max(sh, far * (0.8 if art else 0.0))
            # long shadows of junipers standing off the panel's left edge, reaching back and to the right
            for (fx, fy), (tx, ty), half, sdw in LONG_SHADOWS[art]:
                vx, vy = tx - fx, ty - fy
                ln = math.hypot(vx, vy)
                ax, ay = (x + 0.5 - fx), (y + 0.5 - fy)
                along = (ax * vx + ay * vy) / ln
                across = (-ax * vy + ay * vx) / ln
                if 0 <= along <= ln:
                    w = half * (1 - along / ln) ** 0.6 * (0.75 + 0.5 * vnoise(along, 0, 2.5, sdw))
                    sh = max(sh, smoothstep((w - abs(across)) / 1.2 + 0.5))
            pa = path[y, x]
            if pa > 0:
                c = mix(c, sun_snow(0.92), 0.8 * pa)                  # packed snow, smooth and warm in the sun
            right = path[y, x + 1] if x + 1 < N else 0.0
            if right > 0.5 and pa < 0.5:
                c = mix(c, ramp('co_snow', 5.2 + 0.6 * u), 0.7)      # the bank's blue shadow on its left side
            c = mix(c, ramp('co_snow', 4.0 + 0.8 * u), 0.8 * sh * (1 - 0.4 * pa))
            # the near foreground lies in the deep blue shadow of a rise behind the viewer
            top = NEAR_SHADE[art] + 1.6 * math.sin(x / 6.0 + 1.0) + 0.9 * math.sin(x / 2.7)
            near = smoothstep((y + 0.5 - top) / 1.4)
            if near > 0:
                deep = ramp('co_snow', 4.2 - 1.0 * smoothstep((y - top) / 8))
                c = mix(c, mix(deep, ramp('co_alpenglow', 3.0), 0.12), 0.85 * near * (1 - 0.35 * pa))
            im[y, x] = arr(c)


# small bushes are solid rounded blobs, wider than tall, whose top row is at least two pixels wide and whose sides
# step down a row at a time, so no pixel sticks out as an arm: no plus, cross, T or letter shapes
def thicket_pixels(cx, fy, width, seed):
    """A low thicket of scrub oak: a long mound one or two rows tall, wider than any juniper, ragged on top."""
    rnd = random.Random(seed)
    w = width + 2
    x0 = int(round(cx - w / 2))
    base = int(round(fy)) - 1
    out = {}
    for i in range(w):
        h = 1 if i in (0, w - 1) else (2 if rnd.random() < 0.7 else 1)
        for k in range(h):
            out[(x0 + i, base - k)] = (1 - (k + 0.5) / 2, (i + 0.5) / w * 2 - 1)
    return out


BUSHES = {4: [(2, 3, 3, 2), (2, 2, 3, 2)],
          5: [(2, 3, 3, 3, 2), (2, 3, 3, 2, 2)],
          6: [(2, 3, 3, 3, 3, 2), (2, 2, 3, 3, 3, 2)],
          7: [(2, 3, 3, 3, 3, 3, 2), (2, 2, 3, 3, 3, 3, 2)]}


def bush_pixels(cx, fy, width, seed):
    rnd = random.Random(seed)
    prof = list(rnd.choice(BUSHES[width]))
    if rnd.random() < 0.5:
        prof = prof[::-1]
    top = max(prof)
    x0 = int(round(cx - width / 2))
    base = int(round(fy)) - 1
    out = {}
    for i, h in enumerate(prof):
        for k in range(h):
            out[(x0 + i, base - k)] = (1 - (k + 0.5) / top, (i + 0.5) / width * 2 - 1)
    return out


def _bushes():
    """Junipers and scrub oak in three loose clumps with open snow between them: one between the fins right of the
    path, one right of the far fin, one in the near right foreground: (xa, ya, size, kind, seed)."""
    return sorted([(39.4, 51.4, 2.4, 'juniper', 701), (42.8, 52.4, 2.6, 'oak', 702), (38.4, 53.6, 1.8, 'juniper', 703),
                   (49.6, 49.0, 2.4, 'juniper', 704), (53.4, 48.6, 2.8, 'oak', 705), (57.0, 49.6, 2.0, 'juniper', 706),
                   (45.0, 58.6, 3.4, 'oak', 707), (50.6, 59.4, 3.0, 'juniper', 708)], key=lambda b: b[1])


BUSH_LIST = _bushes()


def bush(im, art, xa, ya, size, kind, seed, hidden):
    """A bush with its foot at art-space (xa, ya): a solid rounded blob, lit on its left, darkest at its foot, a
    short cushion of snow on the sunward part of its top. A juniper is dark blue-green; scrub oak is red-brown with
    its dry leaves. hidden(x, y): pixels where a fin stands in front of it."""
    pl = LAND[art]
    fx, fy = to_px(pl, xa, ya, ART_BASE)
    width = max(4, min(7, int(round(2 * size * pl['sx']))))
    pix = bush_pixels(fx, fy, width, seed) if kind == 'juniper' else thicket_pixels(fx, fy, width, seed)
    tops = {}
    for (x, y) in pix:
        tops[x] = min(tops.get(x, 99), y)
    xs = sorted(tops)
    snow_cols = set(xs[:max(2, int(len(xs) * 0.5))]) if width > 3 else set()
    name = 'co_redrock_juniper' if kind == 'juniper' else 'co_redrock_oak'
    for (x, y), (dep, side) in pix.items():
        if not (0 <= x < N and 0 <= y < N) or hidden(x, y):
            continue
        litv = max(0.0, 0.4 - side) * (1 - dep)
        step = 1.5 + 2.4 * litv + 0.6 * (noise(x, y, seed) - 0.5) - 0.6 * dep
        if kind == 'oak':
            step += 1.4
        c = ramp(name, step)
        a = 1.0
        if kind == 'juniper':
            if y == tops[x] and x in snow_cols:
                c = mix(c, warm_snow(0.6), 0.75)
            elif noise(x, y, seed + 5) > 0.8 and dep < 0.6:
                c = mix(c, warm_snow(0.5), 0.35)                     # a dusting of snow in the boughs
        else:
            a = 0.55 if abs(side) > 0.75 else 0.9                     # the thicket's twiggy edges are soft
            if y == tops[x] and noise(x, 0, seed + 6) > 0.6:
                c = mix(c, warm_snow(0.6), 0.4)
        put(im, x, y, c, a)
    # its short blue shadow on the snow, cast right by the low sun
    y = int(round(fy)) - 1
    for x in range(int(round(fx + width / 2)), int(round(fx + width / 2 + 1.2 * width)) + 1):
        if 0 <= x < N and 0 <= y < N and (x, y) not in pix and not hidden(x, y):
            put(im, x, y, ramp('co_snow', 5.2), 0.4 * (1 - (x - fx - width / 2) / (1.3 * width + 1)))


# ---- one pose

_BACK = {}


def backdrop(art):
    """(behind the fins, the fins' own layer is painted per pose, in front of the fins, its mask)."""
    if art in _BACK:
        return _BACK[art]
    behind = np.zeros((N, N, 3))
    sky(behind, art)
    pc, pv = sample_layer(art, PEAK[art], PEAK_BASE, peak_at)
    behind += (pc - behind) * pv[..., None]
    fc, fv = sample_layer(art, PEAK[art], PEAK_BASE, foothill_at)
    behind += (fc - behind) * fv[..., None]
    ground = behind.copy()
    plain(ground, art)
    pl = LAND[art]
    hor = pl['base'] - (ART_BASE - HORIZON) * pl['sy']
    for y in range(N):
        a = min(1.0, max(0.0, y + 1 - hor))
        behind[y] += (ground[y] - behind[y]) * a
    # bushes behind the fins' feet go behind; those in front go in front
    _, _, cov, _, _, _ = fins(art)
    lo, hi = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    for xa, ya, size, kind, sd in BUSH_LIST:
        foot_fin = None
        for k in FIN_ORDER:
            f = FINS[k]
            top = fin_top(k, xa)
            if top is not None and ya < f['foot']:
                foot_fin = k
        if foot_fin is not None:
            bush(behind, art, xa, ya, size, kind, sd, lambda x, y: cov[y, x] > 0.5)
        else:
            for im in (lo, hi):
                bush(im, art, xa, ya, size, kind, sd, lambda x, y: False)
    mask = np.clip(1 - (hi - lo).mean(axis=2) / 255.0, 0, 1)
    front = lo / np.maximum(mask, 1e-6)[..., None]
    _BACK[art] = (behind, front, mask)
    return _BACK[art]


# ---- the wisp of cloud off the summit

def wisp(im, art, p):
    """A wisp of cloud lifting off the summit and drifting away on the wind: a soft pale veil streaming from just
    below the summit, thinning as it goes, its wisps travelling one pixel a pose, out over the sky to the right. The
    face leaves it out: its summit stands under the date, where nothing may change."""
    e = env(p, WISP)
    if e <= 0 or not art:
        return
    pl = PEAK[art]
    sx, sy = to_px(pl, SUMMIT[0] + 1.0, SUMMIT[1] + 0.8, PEAK_BASE)
    ln, rise, half = (16.0, -0.18, 1.2) if art else (9.0, -0.12, 1.1)
    for y in range(N):
        for x in range(N):
            u = (x + 0.5 - sx) / ln
            if not 0 <= u <= 1.3:
                continue
            mid = sy + rise * (x + 0.5 - sx) - 1.2 * u * u
            w = half * (0.6 + 1.2 * u)
            d = abs(y + 0.5 - mid) / w
            if d > 2.2:
                continue
            ws = 0.7 + 0.3 * math.cos(2 * math.pi * ((x - p) / 8.0 + 0.25 * (y - mid) / 3.0))
            a = math.exp(-1.5 * d * d) * smoothstep(u / 0.06 + 0.3) * (1 - smoothstep((u - 0.5) / 0.75)) * ws * e
            a *= smoothstep((1.3 * e - u) / 0.35) * 0.7
            if not art:
                a *= 1 - CALM[y, x]
            if a > 0.03:
                put(im, x, y, mix(ramp('co_snow', 8.0), warm_snow(0.4), 0.5), round(a * 10) / 10)


# ---- powder off the great fin's top

def powder(im, art, p):
    """Powder sifting off the great fin's top edge in the breeze: a thin veil leaving the crest's right shoulder and
    drifting out and down to the right, thinning as it goes."""
    e = env(p, POWDER)
    if e <= 0:
        return
    pl = LAND[art]
    sx, sy = to_px(pl, 28.0, 8.6, ART_BASE)
    ln = 12.0 * pl['sx']
    for y in range(N):
        for x in range(N):
            u = (x + 0.5 - sx) / ln
            if not 0 <= u <= 1.3:
                continue
            mid = sy + 5.0 * pl['sy'] * u * u + 1.0 * u
            w = 0.7 + 1.6 * u
            d = abs(y + 0.5 - mid) / w
            if d > 2.2:
                continue
            ws = 0.65 + 0.35 * math.cos(2 * math.pi * ((x - p) / 6.0 + 0.3 * (y - mid) / 2.0))
            a = math.exp(-1.6 * d * d) * smoothstep(u / 0.05 + 0.4) * (1 - smoothstep((u - 0.4) / 0.8)) * ws * e
            a *= smoothstep((1.3 * e - u) / 0.35) * 0.75
            if not art:
                a *= 1 - CALM[y, x]
            if a > 0.03:
                put(im, x, y, mix(ramp('co_snow', 8.6), warm_snow(0.5), 0.5), round(a * 10) / 10)


# ---- the flock

BIRD = {
    # a tiny bird seen from the side, never rotated: an uneven shallow V with the wings up, and an uneven caret with
    # them down
    'up': ['xx...x',
           '..xxx.'],
    'glide': ['xxx.xx',
              '...x..'],
    'down': ['..xx..',
             'xx..xx'],
}
BIRD_POSES = ('up', 'glide', 'down', 'glide')
# lanes: (row offset, start offset along the flight, pose phase)
FLOCK = [(0, 0, 0), (3, -7, 2), (-2, -13, 4)]


def birds(im, art, p):
    """Three tiny birds crossing left to right in front of the fins, about 6 px a pose, in lanes with room between
    them, dark plum against the warm rock and the snow."""
    q = p - BIRDS
    if not 0 <= q < 14:
        return
    y0 = 25 if art else 34
    for dy, dx, ph in FLOCK:
        x = -6 + dx + 6 * q
        y = y0 + dy + (1 if (q // 3) % 2 else 0)
        rows = BIRD[BIRD_POSES[(q + ph) % len(BIRD_POSES)]]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == 'x':
                    put(im, x + i, y + j, '#3A2440')


# ---- the bighorn sheep

SHEEP = {
    # facing right, climbing: a cream rump, a dark-brown back, a grey-brown flank, the head raised a row above the
    # back with a 2 px buff horn curled behind it and a pale muzzle, thin legs on the ledge
    'stand': ['....hh.',
              'DDDDBHm',
              'rBBBBD.',
              'rBBBB..',
              '.l.l.l.'],
    'step': ['....hh.',
             'DDDDBHm',
             'rBBBBD.',
             'rBBBB..',
             'l..l..l'],
}
SHEEP_W = 7
SHEEP_LEGEND = {'h': ('co_redrock_sheep', 6.6), 'H': ('co_redrock_sheep', 4.6), 'm': ('co_redrock_sheep', 8.6),
                'D': ('co_redrock_sheep', 1.3),
                'B': ('co_redrock_sheep', 3.4), 'r': ('co_redrock_sheep', 9.8), 'l': ('co_redrock_sheep', 0.8)}
# the ledge they climb across the great fin's lower face
# (art-space column, its row, rise per column); on the face it runs lower, near the fin's foot
LEDGES = {True: (12.0, 47.6, 0.34), False: (12.0, 49.4, 0.30)}


def ledge_row(art, x):
    """The ledge's row (the sheep's feet) at pixel column x in a version."""
    pl = LAND[art]
    LEDGE = LEDGES[art]
    ex, ey = to_px(pl, LEDGE[0], LEDGE[1], ART_BASE)
    return int(round(ey - LEDGE[2] * (x - ex) / pl['sx'] * pl['sy']))


def sheep_period(art):
    """The sheep walk a loop of column places along the ledge: from hidden round the great fin's near end, across
    its face, to hidden round its far end. Returns (the first place's column, the loop's length, even)."""
    pl = LAND[art]
    row = LEDGES[art][1] - 2
    near = to_px(pl, from_local('A', FINS['A']['top'][0][0], row), row, ART_BASE)[0]
    far = to_px(pl, from_local('A', FINS['A']['arete'][1], row), row, ART_BASE)[0]
    x0 = int(math.floor(near)) - SHEEP_W
    length = int(math.ceil(far)) - x0
    return x0, length + (length % 2)


def sheep_steps(p):
    return sum(1 for s in SHEEP_STEPS if s <= p)


def sheep_at(art, p):
    """[(sprite name, x of its left column, row of its feet)] for the two sheep at pose p. They are half a loop
    apart and each walks half the loop a loop: at frame 0 one stands on the great fin's face and the other waits
    behind the near fin; by the loop's end the first has gone round the great fin's end and the second has taken its
    place."""
    x0, L = sheep_period(art)
    half = L // 2
    out = []
    for start in (half, 0):
        s = start + sheep_steps(p) * half // len(SHEEP_STEPS)
        x = x0 + s
        moving = p in SHEEP_STEPS
        out.append(('step' if moving and p % 2 else 'stand', x, ledge_row(art, x + 3)))
    return out


def ledge(im, art):
    """The ledge across the great fin's lower face: a band of snow rising to the right, a shaded underside below."""
    face_a = fins(art)[5]
    pl = LAND[art]
    x0, L = sheep_period(art)
    LEDGE = LEDGES[art]
    ex, ey = to_px(pl, LEDGE[0], LEDGE[1], ART_BASE)
    for x in range(x0, x0 + L + SHEEP_W):
        yf = ey - LEDGE[2] * (x + 0.5 - ex) / pl['sx'] * pl['sy'] - 0.5     # the ledge's top, unrounded
        for y in range(int(yf) - 1, int(yf) + 3):
            if not (0 <= x < N and 0 <= y < N) or face_a[y, x] <= 0.5:
                continue
            snow = max(0.0, min(1.0, y + 1 - yf)) * max(0.0, min(1.0, yf + 1.6 - y))
            under = max(0.0, min(1.0, y - yf - 0.6)) * max(0.0, min(1.0, yf + 2.8 - y))
            put(im, x, y, ramp('co_redrock_shade', 3.0), 0.75 * under)
            put(im, x, y, warm_snow(0.55), 0.85 * snow)


def sheep(im, art, p):
    """The two sheep on their ledge, facing the way they climb, shown only where the great fin's face is open to
    view: they come out from behind the near fin and go round the great fin's far end."""
    face_a = fins(art)[5]
    for name, x0, foot in sheep_at(art, p):
        rows = SHEEP[name]
        y0 = foot - len(rows)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in SHEEP_LEGEND:
                    x, y = x0 + i, y0 + j
                    if 0 <= x < N and 0 <= y < N and face_a[min(N - 1, y + 1), x] > 0.5 and face_a[y, x] > 0.2:
                        put(im, x, y, ramp(*SHEEP_LEGEND[ch]))


# ---- glints on the snow

def glints(im, art, p):
    """A few glints on the fresh snow, each one pixel lit for one pose a loop, well apart."""
    for x, y, at in GLINTS[art]:
        if p == at and 0 <= x < N and 0 <= y < N:
            put(im, x, y, '#FFFCF0', 0.7)


# ---- frames

def frame_at(p, art):
    behind, front, mask = backdrop(art)
    im = behind.copy()
    wisp(im, art, p)
    paint_fins(im, art, p)
    ledge(im, art)
    sheep(im, art, p)
    powder(im, art, p)
    im = im + (front - im) * mask[..., None]
    glints(im, art, p)
    birds(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'redrocks')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'high blue': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
