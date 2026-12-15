"""pronghorn-plains: Eastern Plains, a design of the Colorado series.

The picture. A clear winter morning on Colorado's eastern plains: vast, open, gently rolling shortgrass prairie under
snow, under a huge sky. The sky is the deep saturated blue of the high plains overhead, paling low down to a clear blue
and, just over the horizon, to a thin band of gold, warmest on the left where the low sun stands just off the panel.
The horizon lies low, about two-fifths up the panel. Far off on the right, the western horizon, the Front Range shows
as a thin line of snowy peaks, one rugged mass, pale pink-white on the flanks turned to the morning sun, lilac-blue
on the others. Before it on the far plain stands a weathered fence: four leaning posts and one sagging wire. A low
swell of land crosses the middle, its crest rising on the left to stand against the sky, and a second, nearer swell
rolls across the foreground. The snow is smooth and bright, cream with a little peach, in broad soft gradients; each
swell has a cream rim on its crest and one soft blue shade on its lee. The only other shadows are the long thin ones
of the animals and the grass, laid to the right. Tawny shortgrass pokes up through the snow in a few loose fans of
thin blades, sparse far back and denser near the bottom edge. A small band of six pronghorn on the swell: tan backs,
white bellies and rumps, the bucks with tiny dark horns; two near on the swell's slope, two farther and smaller on the
crest against the sky, and two more off to the right, all with uneven gaps between them. Five graze and one buck stands
watch. No people, no signs, no lettering.

Something alive. The watching buck flares his white rump; the others lift their heads one after another, and the band
bolts to the left across the swell in quick clean bounds, rumps flared, the near ones first, runs off the left edge and
comes back in from the right, slowing to a trot and then to a stand, and the heads go down to graze in their first
places while the buck keeps watch. Ground blizzard: thin pale wisps of snow stream to the left low over the prairie in
the westerly wind, and the grass blades' tips bend as each gust passes. Two faint cloud shadows drift over the snow. A
hawk circles, small: high in the art version's sky, low over the gold band on the face.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the band grazing, the buck on watch (SENTRY). At ALERT his
rump flares and the rest look up; each animal bolts at its own pose and runs for RUN_LEN poses, travelling exactly WRAP
columns so that it ends where it began, then stands and grazes again. The wisps and the gust (once round in 96
columns), the cloud shadows (64 columns) and the hawk all go round a whole number of times a loop. The
pronghorn are hand-drawn sprites in profile (grazing, standing, alert, two gallop poses, trot), in two sizes, never
rotated or scaled, and have no eye pixel. The hawk is a pair of hand-drawn sprites (gliding, banking), mirrored for
direction, a shallow uneven V in one dark tone.

This picture adds co_plains_grass (tawny grass), co_plains_hide (the pronghorn's tan), co_plains_hawk and
co_plains_wood (the fence's weathered wood), and uses the series' ramps and helpers as Maroon Bells set them down.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. Everything that
moves stays below row 28: the hawk circles low over the gold band on the left.
The art version is the same prairie, with the hawk circling high in the open sky.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'pronghorn-plains'
FRAMES, SPEED = 48, 200
META = {"title": "Eastern Plains", "category": "nature",
        "description": "A small band of pronghorn bolts across the snowy eastern plains of Colorado under a huge "
                       "morning sky, an old fence far off and the snowy Front Range on the horizon. "
                       "#colorado #prairie #pixelart"}
# the series' pair: a warm white clock and an alpenglow-pink date
TEXT = ('#FFFAF0', '#FFC4D6')

# ---- the Colorado series' light (as Maroon Bells set it down)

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
    # shortgrass through the snow: deep brown at the roots, umber, tawny, straw gold in the sun
    'co_plains_grass': pk.make_ramp(['#3A2018', '#6A4026', '#9C6A34', '#C89448', '#E6BC6C', '#F6DC9C']),
    # the pronghorn's coat: dark umber (horns), rust brown, tan, warm tan in the sun, pale buff
    'co_plains_hide': pk.make_ramp(['#24140E', '#56301E', '#8E5230', '#BC7842', '#DC9C5C', '#F2C690']),
    # a hawk: dark umber, rufous brown, warm buff underwings
    'co_plains_hawk': pk.make_ramp(['#2A1A1A', '#4E3028', '#7A4C36', '#A87650', '#D2A47A']),
    # weathered fence wood: near-black slate, grey, pale grey
    'co_plains_wood': pk.make_ramp(['#1C1A26', '#34303E', '#504A58', '#767080', '#A49EAC']),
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
    """Snow in the sun, t 0..1: a cool white, through alpenglow pink, to a peach-gold cream."""
    if t < 0.5:
        return mix(ramp('co_snow', 9.2), ramp('co_alpenglow', 6.6), t * 2)
    return mix(ramp('co_alpenglow', 6.6), ramp('co_alpenglow', 8.6), (t - 0.5) * 2)


def sun_snow(t):
    """Sunlit snow on the ground, t 0..1: from the blue at a shadow's edge, through lilac-pink, to a warm cream."""
    if t < 0.5:
        return mix(ramp('co_snow', 6.0), mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), t * 2)
    return mix(mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), ramp('co_alpenglow', 8.2), (t - 0.5) * 2)


# ---- the sky

HORIZON = 39.5          # the far plain's edge


def sky_stops():
    """Top to bottom: deep high-plains blue overhead and behind the text (as Maroon Bells), paling below row 26 to a
    clear pale blue at the horizon."""
    return [(0, ramp('co_sky', 1.2)), (10, ramp('co_sky', 1.9)), (20, ramp('co_sky', 2.6)),
            (26, ramp('co_sky', 3.0)), (30, ramp('co_sky', 3.15)), (33, ramp('co_sky', 3.5)),
            (36, ramp('co_sky', 4.1)), (38, ramp('co_sky', 4.9)), (40, ramp('co_sky', 5.6)), (63, ramp('co_sky', 5.6))]


def sky_colour(y):
    return pk.stops_colour(sky_stops(), y)


def gold(x, y):
    """How much of the gold band shows at a sky pixel: just over the horizon, warmest toward the low sun on the left."""
    low = math.exp(-max(0.0, HORIZON - 0.5 - y) / 2.0)
    side = 0.55 + 0.45 * math.exp(-x / 20.0)
    wide = 0.35 * math.exp(-max(0.0, HORIZON - y) / 7.0) * math.exp(-x / 9.0)     # a soft warmth up the left side
    return min(1.0, low * side + wide)


def sky_at(x, y):
    c = sky_colour(y)
    g = gold(x + 0.5, y + 0.5)
    if g > 0:
        c = mix(c, mix(ramp('co_alpenglow', 7.3), '#FFE2A8', 0.35), 0.85 * g)
    return c


# ---- the land: the far range, the far plain and the swell

# the Front Range on the right, far off: one rugged snowy mass whose ridge steps through notches and summits,
# (column, row of the ridge)
RIDGE = [(39.5, 39.8), (41.5, 38.4), (43.5, 37.4), (45.0, 36.5), (46.5, 36.9), (48.5, 35.7), (50.0, 34.9),
         (51.5, 35.6), (53.0, 36.4), (54.5, 35.8), (56.5, 35.1), (58.0, 35.9), (59.5, 36.7), (61.5, 36.1),
         (63.0, 36.6), (65.0, 37.2)]


def range_top(x):
    """The range's skyline row at column x."""
    for (x0, y0), (x1, y1) in zip(RIDGE, RIDGE[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return HORIZON + 1


def range_lit(x):
    """1 where the ridge climbs to the right: a flank turned east, toward the morning sun; 0 where it falls."""
    for (x0, y0), (x1, y1) in zip(RIDGE, RIDGE[1:]):
        if x0 <= x <= x1:
            return 1.0 if y1 < y0 else 0.15
    return 0.5


def crest(x):
    """The swell's crest, the row where its snow meets the far plain or the sky: high on the left, where it stands
    against the sky, dipping on the right to show the far plain beyond."""
    return 42.6 - 3.7 * math.exp(-((x - 13.0) / 17.0) ** 2) + 0.35 * math.sin(x / 6.1 + 1.0)


def near_swell(x):
    """The crest of a second, nearer low swell, rolling gently across the foreground."""
    return 53.0 + 1.6 * math.sin(x / 13.0 + 0.4) + 0.6 * math.sin(x / 5.3 + 2.0)


def lee(d, x):
    """The soft blue shade on a swell's lee, the slope falling away below its crest toward us, at d rows below the
    crest: one smooth band, deeper toward the right, away from the low sun."""
    if d <= 0:
        return 0.0
    band = smoothstep(d / 1.6) * (1 - smoothstep((d - 3.5) / 6.5))
    return band * (0.45 + 0.55 * smoothstep((x - 4) / 50.0))


def snow_at(x, y):
    """The snow's colour at a ground pixel below the crest: smooth, lit warm by the low sun, cream with a little
    peach, in soft broad gradients, warmer toward us; each of the two low swells catches the light in a cream rim
    on its crest and lies in one soft blue shade on its lee."""
    cr = crest(x)
    near = smoothstep((y - cr) / 22.0)
    lit = 0.40 + 0.06 * near + 0.06 * (vnoise(x, y, (24.0, 6.0), 71) - 0.5)
    lit += 0.25 * math.exp(-((y + 0.5 - cr - 0.7) / 0.8) ** 2)       # the far swell's rim
    ns = near_swell(x)
    lit += 0.2 * math.exp(-((y + 0.5 - ns + 0.6) / 1.0) ** 2)        # the near swell's rim
    c = mix(sun_snow(max(0.0, min(1.0, lit))), ramp('co_alpenglow', 4.4), 0.12)     # a little peach, a little deeper
    shade = max(0.7 * lee(y + 0.5 - cr - 1.0, x), lee(y + 0.5 - ns, x))
    return mix(c, ramp('co_snow', 5.0 + 0.6 * near), 0.85 * shade)


def far_plain_at(x, y):
    """The far plain between the horizon and the swell's crest: flat, hazy, a pale lilac-blue taking the gold on the
    left, a darker faint line of distant grass at the horizon."""
    t = (y + 0.5 - HORIZON) / 3.0
    c = mix(sun_snow(0.36), ramp('co_snow', 6.2), 0.35)
    c = mix(c, warm_snow(0.6), 0.35 * math.exp(-x / 16.0))
    if y == int(HORIZON):
        c = mix(c, ramp('co_plains_grass', 2.4), 0.30)
    return mix(c, sun_snow(0.5), 0.2 * min(1.0, t))


def range_at(x, y):
    """The Front Range: a thin line of snowy peaks far to the west, pale pink-white tips on the flanks turned to the
    sun, lilac-blue on the others, a little hazed; returns (colour, coverage)."""
    cov = 0.0
    lit = 0.0
    for j in range(4):
        for i in range(2):
            fx, fy = x + (i + 0.5) / 2, y + (j + 0.5) / 4
            if fy >= range_top(fx):
                cov += 1 / 8
                lit += range_lit(fx) / 8
    if cov <= 0:
        return None, 0.0
    lit /= cov
    tip = smoothstep(1 - (y + 0.5 - range_top(x + 0.5)) / 2.2)       # the snowy tips, palest
    c = mix(mix(ramp('co_snow', 6.4), ramp('co_alpenglow', 5.4), 0.2), mix(warm_snow(0.6), '#FFF4F0', 0.4 * tip), lit)
    c = mix(c, ramp('co_snow', 6.8), 0.25 * (1 - tip))                  # its foot hazes into the plain
    return mix(c, sky_at(x, y), 0.12), cov


# ---- grass

# patches of tawny shortgrass poking up through the snow, a few loose fans of thin blades: sparse
# far back, denser along the near edge, kept off the pronghorn's places. (x of its middle, row of its feet, blades)
PATCHES = [(4.0, 46.5, 2), (38.0, 48.0, 3), (15.0, 51.5, 2), (42.0, 55.5, 3), (57.0, 56.5, 3), (21.0, 58.0, 3),
           (6.0, 61.5, 4), (31.0, 62.5, 4), (50.0, 61.0, 4)]


def blades():
    """Every blade: (x of its foot, row of its foot, height, lean of its tip, seed). Each patch is a small fan of
    blades one to three pixels apart, at unlike heights, the outer ones leaning outward and the middle ones upright;
    1 px wide, 2-3 px tall, taller toward us."""
    out = []
    for k, (cx, fy, n) in enumerate(PATCHES):
        rnd = random.Random(300 + k)
        near = smoothstep((fy - 44) / 18.0)
        off = -(n - 1)
        for i in range(n):
            h = 2 + (rnd.random() < 0.25 + 0.5 * near)
            lean = -1 if i == 0 else (1 if i == n - 1 else 0)
            out.append((int(round(cx + off)), int(round(fy)) + rnd.choice((-1, 0, 0, 1)), h, lean, rnd.randint(0, 99)))
            off += rnd.choice((1, 2, 2, 3))
    return out


BLADES = blades()


def blade(im, x, fy, h, lean, sd, gust):
    """One blade of grass: umber at its foot, tawny, straw gold at its tip; the tip leans by `lean` and the wind
    bends it one more pixel left while a gust passes."""
    for j in range(h):
        sx = 0
        if j == h - 1:
            sx = lean - (1 if gust and lean >= 0 else 0)
        put(im, x + sx, fy - j, ramp('co_plains_grass', 3.6 + 2.2 * j / max(1, h - 1) + 0.5 * noise(x, j, sd)),
            0.75 if j == 0 else 1.0)


# ---- a weathered fence far off on the plain beyond the swell

POSTS = [(45, 1), (50, -1), (56, 0), (61, 1)]     # (column of its foot, lean of its top), on the far plain


def fence_colour():
    return mix(mix(ramp('co_plains_grass', 2.0), ramp('co_plains_wood', 3.0), 0.5), sky_at(50, 38), 0.3)


def fence(im):
    """A few old leaning posts, three pixels tall, at uneven spacing, and one sagging wire from the top of each to
    the top of the next: the wire rests on the posts' tops, so no post stands above it."""
    col = fence_colour()
    tops = []
    for x, lean in POSTS:
        foot = int(HORIZON) + 1
        for j in range(3):
            put(im, x + (lean if j == 2 else 0), foot - j, col, 0.85)
        tops.append((x + lean, foot - 2))
    for (x0, y0), (x1, y1) in zip(tops, tops[1:]):
        for x in range(x0 + 1, x1):
            t = (x - x0) / (x1 - x0)
            y = y0 + (y1 - y0) * t + 0.9 * math.sin(math.pi * t)
            yi = int(math.floor(y))
            put(im, x, yi, col, 0.55 * (1 - (y - yi)))
            put(im, x, yi + 1, col, 0.55 * (y - yi))


# ---- the hawk

HAWK = {
    # gliding, facing right: a shallow, uneven V, wings raised a little
    'glide': ['kk.....',
              '..kk.kk',
              '....k..'],
    # banking into the turn: one wing high, one low
    'bank': ['.k.....',
             'k.kk...',
             '....kkk'],
}


def hawk_state(art, p):
    """(sprite, facing, x, y of its top-left) at pose p: once round its circle a loop, seen from the side and far off,
    so a flat ellipse; banking at its ends, facing the way it flies."""
    if art:
        cx, cy, rx, ry, turns = 34.0, 12.0, 13.0, 2.6, 1
    else:
        cx, cy, rx, ry, turns = 15.0, 30.2, 6.5, 1.3, 1
    a = 2 * math.pi * turns * p / BEATS + 0.6
    x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
    dx = -math.sin(a)
    facing = 1 if dx > 0 else -1
    name = 'bank' if abs(math.sin(a)) < 0.45 else 'glide'
    return name, facing, int(round(x - 3)), int(round(y - 1))


def hawk(im, art, p):
    name, facing, x0, y0 = hawk_state(art, p)
    rows = HAWK[name] if facing > 0 else [r[::-1] for r in HAWK[name]]
    c = ramp('co_plains_hawk', 3.6) if art else ramp('co_plains_hawk', 1.0)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'k':
                put(im, x0 + i, y0 + j, c)


# ---- the pronghorn

# hand-drawn in profile, facing left. T: tan back in the sun, t: tan in shade, W: white rump and throat in the sun,
# w: white belly in shade, R: the rump flared white (alert and running), k: dark horn, l: leg.
BIG = {
    'graze': ['..TTTW',
              '.tTTTW',
              't.lwwl',
              '..l..l'],
    'stand': ['.k....',
              'TT....',
              '.T....',
              '.TTTTW',
              '.lwwTW',
              '.l..l.',
              '.l..l.'],
    'alert': ['.k....',
              'TT....',
              '.T....',
              '.TTTRR',
              '.lwwRR',
              '.l..l.',
              '.l..l.'],
    'reach': ['TT....',
              '.TTTRR',
              '.lwwRR',
              'l....l'],
    'gather': ['TT....',
               '.TTTRR',
               '.lwwRR',
               '..l.l.'],
    'trot': ['.k....',
             'TT....',
             '.T....',
             '.TTTRR',
             '.lwwRR',
             '..l.l.',
             '.l...l'],
}
SMALL = {
    'graze': ['..TTW',
              '.tTTW',
              't.l.l'],
    'stand': ['.k...',
              'TT...',
              '.TTTW',
              '.lwTW',
              '.l.l.'],
    'alert': ['.k...',
              'TT...',
              '.TTTR',
              '.lwTR',
              '.l.l.'],
    'reach': ['TT...',
              '.TTTR',
              '.lwTR',
              'l...l'],
    'gather': ['TT...',
               '.TTTR',
               '.lwTR',
               '..ll.'],
    'trot': ['.k...',
             'TT...',
             '.TTTR',
             '.lwTR',
             '..l.l'],
}
HIDE = {'T': ('co_plains_hide', 7.2), 't': ('co_plains_hide', 5.8), 'l': ('co_plains_hide', 5.0),
        'k': ('co_plains_hide', 1.2)}

# the band, in their frame-0 places: (size, buck, x of the sprite's left, lane: rows below the crest, run start pose)
BAND = [('small', True, 7.0, 0.6, 7), ('small', False, 12.0, 0.9, 7),
        ('big', True, 22.0, 8.6, 6), ('big', False, 30.0, 11.8, 6),
        ('small', False, 44.0, 4.6, 8), ('small', True, 53.0, 2.6, 8)]
SENTRY = 2               # the buck who stands watch while the others graze
WRAP = 72                # each pronghorn runs this far: off the left edge and back in from the right
RUN_LEN = 18             # poses from the bolt to the stand
ALERT = 4                # the sentry's rump flares: the band looks up


def run_dist(p, s):
    """How far a pronghorn that bolts at pose s has run by pose p (0..WRAP): quick to start, a steady gallop, then a
    slowing trot into its place."""
    u = (p - s) / RUN_LEN
    if u <= 0:
        return 0.0
    if u >= 1:
        return float(WRAP)
    def speed(t):                      # up fast, a steady gallop, eased off over the last part
        if t < 0.1:
            return t / 0.1
        if t < 0.62:
            return 1.0
        return max(0.0, 1 - (t - 0.62) / 0.38) ** 1.3
    n = 200
    tot = sum(speed((i + 0.5) / n) for i in range(n))
    part = sum(speed((i + 0.5) / n) for i in range(int(u * n)))
    return WRAP * part / tot


def animal_state(i, p):
    """(sprite rows, x, feet row, size) of the i-th pronghorn at pose p. The sentry stands watch, flares his rump, and
    the others lift their heads one after another; they bolt, gallop (reach and gather by turns), trot and stand, and
    put their heads down again; the sentry ends standing watch."""
    size, buck, x0, lane, start = BAND[i]
    sheet = BIG if size == 'big' else SMALL
    d = run_dist(p, start)
    v = d - run_dist(p - 1, start)
    x = x0 - d
    if x < -8:
        x += WRAP
    head_up = ALERT + (0 if i == SENTRY else 1 + i % 2)
    graze_again = start + RUN_LEN + 1 + i % 3
    if p < head_up:
        name = 'stand' if i == SENTRY else 'graze'
    elif d <= 0:
        name = 'alert'
    elif d >= WRAP:
        name = 'stand' if (i == SENTRY or p < graze_again) else 'graze'
    elif v > 2.2:
        name = 'reach' if (p - start) % 2 else 'gather'
    else:
        name = 'trot' if p % 2 else 'stand'
    rows = sheet[name]
    if not buck:
        rows = [r.replace('k', '.') for r in rows]
    cx = int(round(x))
    feet = crest(cx + 3) + lane
    return rows, cx, int(round(feet)), size


def animal_colour(ch, size, feet):
    far = 1.0 if size == 'small' else 0.0
    if ch in HIDE:
        c = ramp(*HIDE[ch])
    elif ch == 'W':
        c = warm_snow(0.8)
    elif ch == 'R':
        c = '#FFFAF2'
    else:            # w: the white belly in its own shade
        c = mix(ramp('co_snow', 7.6), warm_snow(0.5), 0.4)
    return mix(c, sky_at(40, 37), 0.12 * far)


def band_order():
    return sorted(range(len(BAND)), key=lambda i: crest(BAND[i][2]) + BAND[i][3])


def pronghorn_shadows(im, p):
    """Each pronghorn's long shadow, laid along the snow to the right: every pixel of it moved right by 1.8 times its
    height above the feet, and a little toward us, so the legs show in it."""
    for i in band_order():
        rows, x0, feet, size = animal_state(i, p)
        h = len(rows)
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch == '.':
                    continue
                up = h - 1 - j
                put(im, x0 + k + int(round(1.8 * up)) + 1, feet + int(round(0.15 * up)), ramp('co_snow', 4.4),
                    0.5 if size == 'big' else 0.38)


def pronghorn(im, p):
    """The band at pose p, far first."""
    for i in band_order():
        rows, x0, feet, size = animal_state(i, p)
        h = len(rows)
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch != '.':
                    put(im, x0 + k, feet - h + 1 + j, animal_colour(ch, size, feet))


# ---- wind: ground blizzard and gusts, cloud shadows

WISP_PERIOD = 96         # the wisps go round once a loop, 3 px a pose
# each stream: (row above the crest line's lane, phase, length, strength)
WISPS = [(3.0, 8.0, 22.0, 0.75), (7.5, 47.0, 26.0, 0.8), (12.0, 80.0, 20.0, 0.7), (16.0, 25.0, 30.0, 0.85),
         (19.5, 63.0, 18.0, 0.75), (10.0, 5.0, 14.0, 0.65)]


def wisp_alpha(x, y, p):
    """The low ground blizzard: long thin streams of blown snow hugging the ground, streaming left with the wind."""
    a = 0.0
    for lane, ph, ln, st in WISPS:
        u = (x + 3 * p - ph) % WISP_PERIOD
        if u > ln:
            continue
        t = u / ln
        mid = crest(x) + lane + 0.8 * math.sin((x + 3 * p) / 7.0 + ph)
        across = abs(y + 0.5 - mid)
        thick = 0.45 + 0.45 * math.sin(math.pi * t) ** 0.5
        body = smoothstep(t / 0.12) * (1 - t) ** 0.8
        a = max(a, st * body * math.exp(-(across / thick) ** 2))
    return a


def gust(x, p):
    """A gust: one cosine hump 40 px long travelling left with the wisps, 0..1."""
    u = ((x + 3 * p - 20) % WISP_PERIOD) / 40.0
    return 0.5 - 0.5 * math.cos(2 * math.pi * u) if u < 1 else 0.0


CLOUDS = [(6.0, 55.0, 18.0, 4.5), (40.0, 46.5, 14.0, 3.0)]     # (x at pose 0, row, half-width, half-height)


def cloud_shadow(x, y, p):
    """Two cloud shadows drifting left over the snow, 2 px a pose, round once a loop: soft rounded shapes."""
    a = 0.0
    for cx, cy, rx, ry in CLOUDS:
        dx = ((x + 0.5 - cx + 2 * p + 32) % 64) - 32
        d = math.hypot(dx / rx, (y + 0.5 - cy) / ry)
        a = max(a, 1 - smoothstep((d - 0.55) / 0.6))
    return a


# ---- one pose

_STILL = {}


def still(art):
    """What never moves: the sky, the range, the far plain, the swells' snow and the far fence; and the ground mask
    (1 on the land)."""
    if art in _STILL:
        return _STILL[art]
    im = np.zeros((N, N, 3))
    land = np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            if y + 0.5 < HORIZON:
                c = sky_at(x, y)
                rc, rcov = range_at(x, y)
                if rcov > 0:
                    c = mix(c, rc, rcov)
            else:
                c = far_plain_at(x, y)
            im[y, x] = arr(c)
            top = crest(x + 0.5)
            if y + 1 > top:
                cov = min(1.0, y + 1 - top)
                put(im, x, y, snow_at(x, y), cov)
                land[y, x] = cov
            if y + 0.5 >= HORIZON:
                land[y, x] = max(land[y, x], 0.6)
    fence(im)
    _STILL[art] = (im, land)
    return _STILL[art]


def frame_at(p, art):
    base, land = still(art)
    im = base.copy()
    # the long thin shadows on the snow, to the right of each blade and each pronghorn
    for (x, fy, h, lean, sd) in BLADES:              # each blade's thin shadow, laid along the snow to the right
        for i in range(1, 2 * h + 1):
            put(im, x + i, fy, ramp('co_snow', 5.0), 0.4 * (1 - i / (2 * h + 1)))
    pronghorn_shadows(im, p)
    for (x, fy, h, lean, sd) in BLADES:
        blade(im, x, fy, h, lean, sd, gust(x, p) > 0.5)
    # cloud shadows and the ground blizzard, over the land only
    shade = arr(ramp('co_snow', 5.4))
    blown = arr(ramp('co_snow', 9.6))
    for y in range(int(HORIZON), N):
        for x in range(N):
            if land[y, x] <= 0:
                continue
            c = cloud_shadow(x, y, p)
            if c > 0.01:
                im[y, x] += (shade - im[y, x]) * 0.18 * c * land[y, x]
            w = wisp_alpha(x, y, p)
            if w > 0.02:
                im[y, x] += (blown - im[y, x]) * w * land[y, x]
    pronghorn(im, p)
    hawk(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'prairie')


if __name__ == '__main__':
    if os.environ.get('QUICK'):
        from PIL import Image
        out = os.path.join(os.path.expanduser('~/.cache/pixoo-designs'), SLUG)
        os.makedirs(out, exist_ok=True)
        for art in (False, True):
            fr = film(art)
            lum = (fr[0] @ np.array([0.299, 0.587, 0.114])).mean()
            print('art' if art else 'face', 'frame-0 luma %.1f' % lum)
            keys = [int(a) for a in os.environ.get('KEYS', '0,9,13,16,19,23,30,40').split(',')]
            sheet = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
            for i, k in enumerate(keys):
                sheet.paste(Image.fromarray(fr[k].astype('uint8')).resize((512, 512), 0), (i % 4 * 516, i // 4 * 516))
            sheet.save(os.path.join(out, 'q-%s.png' % ('art' if art else 'face')))
            sm = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
            for i, k in enumerate(keys):
                im = Image.fromarray(fr[k].astype('uint8'))
                sm.paste(im, (8 + i * 136, 8))
                sm.paste(im.resize((128, 128), 0), (8 + i * 136, 80))
            sm.save(os.path.join(out, 'qp-%s.png' % ('art' if art else 'face')))
        sys.exit(0)
    keep = {sky_colour(y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'high blue': sky_stops()[:5]}, keep=keep)
    pk.finish(problems, code)
