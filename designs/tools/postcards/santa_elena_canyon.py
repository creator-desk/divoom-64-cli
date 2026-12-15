"""santa-elena-canyon: Santa Elena Canyon, in the Texas series.

The picture. We sit low on the Rio Grande and look up the canyon. Two sheer limestone walls stand out of the water and
run off the top of the panel. The left one holds the last warm light, pale gold with level ledges and dark streaks
where water has run down it; the right one is in violet shade. They close on a narrow strip of evening sky, with a far
bend of the lit wall at its foot. The river is calm, jade in the shade and bronze under the lit wall, and holds both
walls upside down. A small gravel bar with a stand of green cane lies at the right. One yellow canoe with two small
paddlers, seen from behind, makes the scale.

The story, once a loop (48 frames at 200 ms), on the series' shared three-frame beat (`beat`), so there are 32 poses.
The canoe rests on the water. Its two paddlers take four strokes and it draws away from us up the canyon; the wake
opens behind it and breaks the reflection. They lift their paddles, the slow current brings the canoe back to where it
was, and the mirror heals. Cliff swallows, dark against the sky and pale against the
shaded wall, loop all the while: three in the art version, two on the face.

How it is drawn. The canyon is a small piece of land: two banks in plan (`banks`), and a wall that climbs in an uneven
stair of sheer faces and narrow ledges (`land`). One ray per pixel finds what it sees, so the ledges of both walls run
together toward the bend, and the same rays turned at the water's surface give the true reflection. Tones are whole
ramp steps. On the face the shaded wall stands behind the clock and date, kept quiet there and no lighter than
TEXT_MAX_LUMA, and the lit wall beside them is a nearer cliff drawn by hand (`cliff`): level beds, two setbacks and a
slope of fallen blocks that opens toward us at the water.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'santa-elena-canyon'
FRAMES, SPEED = 48, 200
META = {"title": "Santa Elena Canyon", "category": "nature",
        "description": "A small yellow canoe drifts between the sheer limestone walls of Santa Elena Canyon on the Rio "
                       "Grande, with swallows in the strip of sky above. #texas #canyon #pixelart"}
# the series' pair, and the highest relative luminance behind it
TEXT = ('#FFF6E0', '#FFD080')
TEXT_MAX_LUMA = 0.112

# From the series' opener: the evening sky and limestone. The rest are this canyon's own.
pk.register_ramps({
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    # limestone in violet shade, and the same stone in low sun
    'tx_elena_shade': pk.make_ramp(['#1C1844', '#332C62', '#4A4078', '#685A8E', '#8C7CA4', '#B4A0B4']),
    'tx_elena_sun': pk.make_ramp(['#4C3A68', '#80608A', '#BC8A86', '#E2B286', '#F6D8A0', '#FFF4D2']),
    # the river: dark jade, jade, bronze, and the sky's shine
    'tx_elena_river': pk.make_ramp(['#0E1A3A', '#123848', '#1C5A5C', '#35806E', '#8A8E62', '#D0A868', '#FBE2AC']),
    # river cane, and the gravel it stands on
    'tx_elena_cane': pk.make_ramp(['#0E2838', '#1C4A40', '#3A7844', '#78A84A', '#BED060', '#F2EE9C']),
})


# ---- helpers shared with the series

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    return np.round(np.asarray(step, float) * per) / per


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] += (arr(c) - im[y, x]) * a


# ---- the canyon as a piece of land, in metres: x to the right, z up the canyon, the water at height 0

# what each version sees: the eye's column and row on the panel, its height, how many pixels a metre is at 1 m, and how
# far it stands to the right of the river's middle. close: how many metres nearer the shaded wall's far part comes, so
# that it stands behind the whole of the clock on the face
VIEW = {True: dict(vx=30.0, vy=43.0, eye=3.8, f=52.0, off=0.0, close=0.0),
        False: dict(vx=13.0, vy=45.0, eye=3.8, f=52.0, off=-5.0, close=5.5)}

# the banks in plan, (distance, metres): buttresses that stand out into the river and bays between them
LEFT = [(0, -21), (27, -20), (30, -17), (43, -18), (46, -14.5), (70, -17), (74, -12.5), (104, -15), (110, -9.5),
        (140, -11), (150, -3), (176, 8), (200, 30), (400, 60)]
RIGHT = [(0, 21), (31, 20), (34, 15.5), (52, 18), (56, 13), (82, 16), (87, 9.5), (118, 12), (124, 6), (150, 9),
         (190, 34), (400, 70)]
# the height of each wall's rim along the canyon
RIM_L = [(0, 130), (70, 126), (104, 112), (108, 98), (140, 94), (146, 78), (170, 70), (184, 62), (220, 58), (400, 50)]
RIM_R = [(0, 140), (92, 130), (100, 116), (126, 112), (132, 96), (400, 90)]
# a wall climbs in faces and ledges: (setback, share of its height)
STAIR = [(-1, -0.1), (0, 0), (0.7, 0.03), (1.4, 0.20), (2.6, 0.215), (3.2, 0.47), (4.4, 0.485), (5.0, 0.72), (6.8, 0.74),
         (7.6, 1.0), (40, 1.02), (200, 1.02)]
LEDGES = (0.2, 0.47, 0.72)


def banks(z, close=0.0):
    """The left and right bank at a distance up the river, roughened by flutes and clefts."""
    rough = 1.5 * (vn(z, 0 * z, 9, 3) - 0.5) + 0.8 * (vn(z, 0 * z, 3.6, 4) - 0.5)
    rough2 = 1.5 * (vn(z, 0 * z, 10, 13) - 0.5) + 0.8 * (vn(z, 0 * z, 4.0, 14) - 0.5)
    return np.interp(z, *zip(*LEFT)) + rough + 0.45 * close * ease((z - 40) / 30), np.interp(z, *zip(*RIGHT)) + rough2 - close * ease((z - 40) / 30)


def land(x, z, close=0.0):
    """The height of the land at a place, and which wall it belongs to (0 left, 1 right)."""
    a, b = banks(z, close)
    out_l, out_r = a - x, x - b
    right = out_r > out_l
    rim = np.where(right, np.interp(z, *zip(*RIM_R)), np.interp(z, *zip(*RIM_L)))
    return rim * np.interp(np.where(right, out_r, out_l), *zip(*STAIR)), right, rim


def look(art):
    """What each pixel sees: the distance, height and place of the rock it meets (z = inf for sky), and for the water
    the same along the ray turned up at the surface."""
    V = VIEW[art]
    dx, dy = (XX + 0.5 - V['vx']) / V['f'], (V['vy'] - YY - 0.5) / V['f']
    z_hit, y_hit, right, share = np.full((N, N), np.inf), np.zeros((N, N)), np.zeros((N, N), bool), np.zeros((N, N))
    wet, z_water = np.zeros((N, N), bool), np.full((N, N), np.inf)
    done = np.zeros((N, N), bool)
    z = 5.0
    while z < 420:
        x = V['off'] + dx * z
        y = np.where(wet, -V['eye'] - dy * z, V['eye'] + dy * z)
        h, r, rim = land(x, np.full((N, N), z), V['close'])
        hit = ~done & (h > np.maximum(y, 0.02))
        z_hit[hit], y_hit[hit], right[hit], share[hit] = z, y[hit], r[hit], (y / rim)[hit]
        done |= hit
        under = ~done & ~wet & (y < 0)
        wet |= under
        z_water[under] = z
        z *= 1.006
    return dict(z=z_hit, y=y_hit, right=right, share=share, wet=wet, zw=z_water)


def rock(S, art):
    """The walls' tones: (is it sunlit, ramp step), for every pixel that sees rock. The sun is low, over the right
    wall's rim: the left wall's long faces take it, its buttresses' ends toward us are in rose half-shade."""
    f = VIEW[art]['f']
    z, y, share = np.where(np.isfinite(S['z']), S['z'], 400), S['y'], S['share']
    left = np.interp(z + 1, *zip(*LEFT)) - np.interp(z - 1, *zip(*LEFT))
    rightward = np.interp(z - 1, *zip(*RIGHT)) - np.interp(z + 1, *zip(*RIGHT))
    end = ease(np.where(S['right'], rightward, left) / 1.2)               # 1 where the rock faces us
    grain = vn(z, y * 0.16, 4, 21) - 0.5
    block = vn(z * 0.8, y * 0.7, 9, 22) - 0.5
    line, lip = np.zeros((N, N)), np.zeros((N, N))                        # each ledge: a pale lip, a dark line under it
    rim = y / np.maximum(share, 1e-3)
    for s in LEDGES + (0.1, 0.34, 0.6, 0.86):
        main = s in LEDGES
        wander = 0.014 * (vn(z, 0 * z, 14, int(s * 100)) - 0.5)
        off = (share - s - wander) * rim * f / z
        there = 1.0 if main else (1.0 if s == 0.1 else 0.7) * (vn(z, 0 * z, 11, 40 + int(s * 100)) > 0.45)
        line = np.maximum(line, (np.abs(off + 1.0) < 0.5) * there)
        if main:
            lip = np.maximum(lip, (np.abs(off) < 0.5) * 1.0)
    streak = np.zeros((N, N))                                             # dark stains where water runs from a ledge
    for i, (s, long) in enumerate(((0.2, 0.15), (0.47, 0.24), (0.72, 0.22), (1.0, 0.26))):
        run = vn(z, 0 * z, 3.0 + 0.02 * z, 60 + i)
        down = (s - share) / long
        streak = np.maximum(streak, (run > 0.70) * (down > 0) * (down < 0.4 + 1.0 * vn(z, 0 * z, 2.6, 70 + i)))
    bed = np.interp(share, [0, .1, .11, .2, .21, .34, .35, .47, .48, .6, .61, .72, .73, .86, .87, 1],   # each bed its own tone
                    [0, 0, -.5, -.5, .7, .7, -.4, -.4, .6, .6, -.7, -.7, .5, .5, -.3, -.3])
    far = np.clip((z - 45) / 110, 0, 1)
    foot = ease((0.10 + 0.07 * vn(z, 0 * z, 12, 31) - share) / 0.03)       # the far rim's shadow along the foot
    dim = 1 - 0.75 * ease((z - 62) / 40)                                  # far ledges soften, or they are specks
    plain = 1.0 if art else 0.45                                          # a narrow strip with upright stripes is a birch
    sun = 7.3 - 2.0 * end * plain + 0.5 * grain * plain + 1.3 * block * plain + bed * (2 - plain) \
        + 1.3 * lip * dim - 2.8 * line * dim - 1.8 * streak * (1 - 0.5 * end) * plain
    sun = sun - 2.4 * foot * (1 - 0.6 * end) + 0.5 * share
    sun = np.where(z > 142, 4.4 + 1.0 * (share > 0.47) - 1.0 * (np.abs(share - 0.45) < 0.03), sun)     # the far bend, in haze
    shade = 2.0 + 1.3 * end + 0.8 * grain + (0.5 + 0.8 * ease(share / 0.6)) * block + 0.6 * bed + 1.1 * lip - 1.3 * line - 1.3 * streak + 2.6 * far
    shade = shade + 1.2 * ease((0.2 - share) / 0.2)                       # light thrown up off the water
    return ~S['right'], np.where(S['right'], np.clip(shade, 0.3, 7), np.clip(sun, 2.0, 9.4))


SKY = {True: [(0, 1.6), (8, 3.0), (14, 5.0), (19, 7.2), (25, 9.0), (63, 9.6)],
       False: [(0, 1.8), (10, 3.6), (18, 5.8), (25, 8.0), (30, 9.2), (63, 9.6)]}


def still(art):
    """Everything that never moves: the picture, and the river as ramp steps so that a wake can be laid on it."""
    S = look(art)
    sky = np.interp(YY, *zip(*SKY[art]))
    im = colours('tx_sky', whole(sky, 4))
    lit, step = rock(S, art)
    if not art:                                                          # a quiet wall behind the clock and date
        most = np.interp(YY, [0, 25, 33], [3.4, 3.4, 8])
        calm = ease((32 - YY) / 6)
        step = np.where(lit, step, np.minimum(most, step + (2.2 - step) * 0.45 * calm))
    solid = np.isfinite(S['z']) & ~S['wet']
    tone = whole(step)
    im[solid & lit] = colours('tx_elena_sun', tone)[solid & lit]
    im[solid & ~lit] = colours('tx_elena_shade', tone)[solid & ~lit]
    # the river: each thing it mirrors as a step of its own ramp
    open_sky = ~np.isfinite(S['z'])
    river = np.where(open_sky, 8.6, np.where(lit, 2.2 + 0.78 * step, 0.7 + 0.62 * step))
    river = river - 1.0 * np.clip((YY - 48) / 15, 0, 1)
    pad = np.where(S['wet'], river, np.nan)                               # a river holds broad shapes, not grain
    wide = np.stack([np.roll(pad, i, 1) for i in range(-3, 4)])
    river = np.where(S['wet'], np.nanmean(np.where(np.isfinite(wide), wide, pad), axis=0), 0)
    return im, river, S['wet'], solid


# ---- the lit cliff on the face, drawn by hand: it stands nearer than in the art version

# its outline: (row, last column), a straight face down to each setback, then the talus running out into the river
EDGE = [(0, 7), (3, 7), (4, 8), (14, 8), (15, 12), (20, 12), (21, 13), (30, 13), (31, 16), (38, 16), (40, 19), (42, 20), (44, 24),
        (46, 26), (47, 29)]
# its beds: (row at the outline, rows higher at the panel's left edge)
BEDS = [(5.6, 4), (14.6, 5), (30.6, 2), (36.6, 1)]
# cracks: (column, from row, to row, how dark)
CRACKS = [(8, 16, 27, 1.8), (2, 12, 19, 1.2)]
FOOT = 47


def cliff(im, river, wet):
    """Level beds, each with a lit lip over a shaded underside that runs on to the panel's edge, two setbacks, and a
    slope of fallen blocks at the water."""
    edge = np.interp(YY, *zip(*EDGE))
    on = (XX <= np.round(edge)) & (YY <= FOOT)
    step = np.full((N, N), 6.6)
    for i, (row, rise) in enumerate(BEDS):
        line = np.round(row - rise * np.clip(1 - XX / np.interp(row, *zip(*EDGE)), 0, 1)
                        + 1.6 * (vn(XX, 0 * XX, 4, 90 + i) - 0.5))
        below = YY - line
        step = np.where(below >= 0, (7.2, 6.4, 7.0, 5.8)[i], step)
        worn = vn(XX, 0 * XX, 3, 95 + i)                                  # where the ledge has broken away
        step = np.where(below == 0, np.where(worn > 0.36, 9.2, 7.4), step)                         # the lip, in the sun
        step = np.where((below == -1) | ((below == -2) & (worn > 0.55)), np.where(worn > 0.3, 3.0, 4.6), step)   # shade
    step = step + 0.9 * np.round(vn(XX + 0.3 * YY, YY * 0.5, 7, 81) * 2 - 1)
    step = np.where((XX >= np.round(edge) - 1) & (step > 5), step - 1.6, step)                     # the face that turns away
    for x, a, b, dark in CRACKS:                                           # a few upright cracks, none across a bed
        step = np.where((XX == x + (YY > (a + b) / 2)) & (YY >= a) & (YY <= b), step - dark, step)
    blocks = 5.6 + 2.6 * (vn(XX * 0.8, YY * 1.3, 2.2, 83) - 0.5) + 0.5 * np.round(vn(XX, YY, 5, 84) * 2 - 1)
    talus = (YY > 37 + 4 * np.clip(1 - XX / 14, 0, 1)) & on
    step = np.where(talus, blocks - 1.4 * (YY >= FOOT), step)
    step = whole(np.clip(step, 2, 9.4))
    im[on] = colours('tx_elena_sun', step)[on]
    for y in range(FOOT + 1, N):                                           # and upside down in the river
        up = 2 * FOOT + 1 - y
        mine = XX[y] <= np.round(edge[up]) - 1
        river[y, mine] = (2.4 + 0.62 * np.convolve(np.pad(step[up], 2, mode='edge'), np.ones(5) / 5, 'valid')
                          - 0.06 * (y - FOOT))[mine]
        wet[y] |= mine
    wet &= ~on


# ---- the gravel bar and its cane

BAR = {True: (44, 53.5), False: (45, 54.5)}
# stalks: (columns from the bar's left end, height, lean at the tip, brighter by)
CANE = [(6, 5, -1, -1), (8, 8, -2, 0), (9, 10, -1, .6), (10, 7, 0, -.6), (11, 12, 1, .8), (12, 9, 0, -.4), (13, 11, 2, .4),
        (14, 8, 1, -.8), (15, 13, 2, 1), (16, 9, 2, .4), (17, 8, 2, -.6), (18, 12, 3, .6), (19, 9, 2, 0), (20, 10, 1, .4)]


def bar(im, river, wet, art):
    """A low tongue of pale gravel, wet along its edge, with cane on it and both their reflections in the river."""
    x0, row = BAR[art]
    u = XX - x0
    top = row - 1.6 * ease(u / 9) + 0.6 * (vn(XX, 0 * XX, 3, 5) - 0.5)
    foot = row + 0.2 + 3.0 * ease(u / 16) + 0.8 * (vn(XX, 0 * XX, 4, 6) - 0.5)
    on = (u >= 0) & (YY >= np.round(top)) & (YY <= np.round(foot))
    under = (u >= 1) & ~on & (YY > foot) & (YY < foot + 8 * ease(u / 12))
    river[under & wet] = np.minimum(river, whole(1.0 + 1.2 * vn(XX, YY * 2, 3, 8)))[under & wet]
    stones = 5.6 + 2.0 * (vn(XX, YY * 1.6, 2.0, 9) - 0.5) - 1.6 * (YY >= np.round(foot)) + 0.8 * (YY <= np.round(top))
    im[on] = colours('tx_elena_shade', whole(np.clip(stones, 3, 8)))[on]
    wet &= ~on
    for dx, tall, lean, more in CANE:
        for j in range(tall):
            t = j / (tall - 1)
            x, y = int(round(x0 + dx + lean * t * t)), int(round(row - 0.6 - j))
            if 0 <= x < N:
                im[y, x] = colours('tx_elena_cane', np.array(float(whole(2.2 + more + 3.4 * t))))
                wet[y, x] = False
        if tall > 8:                                                     # a pale plume that leans off the tip
            side = 1 if lean > 0 else -1
            dot(im, x + side, y - 1, ramp('tx_elena_cane', 8 + more))
            dot(im, x, y, ramp('tx_elena_cane', 7 + more))


# ---- the canoe, seen from behind, its bow up the canyon to the left

HULL = ['Y................',
        'yYYkkkYY.........',
        '.dyYYYkkkkkYY....',
        '...ddyyYYYkkkkYYY',
        '......dddyyyYYYy.',
        '..........dddd...']
CREW = ['.hh.',
        'hhhH',
        '.sS.',
        'ttT.']
SEATS = ((3, -2), (10, 0))                                               # bow, stern: the sprite's corner in the hull
WEAR = ({'h': '#F4EADC', 'H': '#C8B8C0', 't': '#F0705C', 'T': '#B84454'},
        {'h': '#4A6CC8', 'H': '#30489C', 't': '#8CD0E8', 'T': '#4C94C0'})
PAINT = {'Y': '#FFE070', 'y': '#F4B838', 'd': '#B87830', 'k': '#5A3848', 's': '#C88868', 'S': '#A06854', 'p': '#E0AC78',
         'b': '#F6E0B4', 'q': '#7A4A44'}
# each stroke: the bow's paddle on the near side, the stern's on the far side; a hand's stub of the shaft and the blade,
# so that no shaft lies across the pale gunwale
STROKE = {'rest': [],
          'reach': [(2, 0, 'p'), (1, 1, 'q'), (0, 2, 'b'), (-1, 3, 'b'), (13, 1, 'p'), (14, 0, 'p'), (15, -1, 'b'), (16, -1, 'b')],
          'catch': [(2, 1, 'q'), (2, 2, 'q'), (2, 3, 'b'), (2, 4, 'b'), (13, 1, 'p'), (14, 1, 'p'), (15, 2, 'b'), (16, 2, 'b')],
          'pull': [(4, 2, 'q'), (4, 3, 'q'), (5, 4, 'b'), (5, 5, 'b'), (13, 1, 'p'), (14, 1, 'p'), (15, 2, 'p'), (16, 2, 'p'),
                   (17, 3, 'b'), (18, 4, 'b')]}
HOME = {True: (31, 55), False: (25, 55)}
POSE = {4: 'reach', 5: 'catch', 6: 'pull', 7: 'reach', 8: 'catch', 9: 'pull', 10: 'reach', 11: 'catch', 12: 'pull',
        13: 'reach', 14: 'catch', 15: 'pull'}
# steps up the river at each pose: four strokes, a glide, and the current's slow return
WAY = (0, 0, 0, 0, 0, 1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 8, 8, 9, 9, 9, 8, 8, 7, 6, 5, 5, 4, 3, 2, 1, 1, 0)


def place(art, p):
    x, y = HOME[art]
    s = WAY[p % BEATS]
    return x - int(round(0.7 * s)), y - int(round(0.5 * s))


def canoe(p):
    """The canoe at pose p as {(column, row): colour} about the hull's corner."""
    out = {}
    for j, r in enumerate(HULL):
        for i, ch in enumerate(r):
            if ch != '.':
                out[i, j] = PAINT[ch]
    for (sx, sy), wear in zip(SEATS, WEAR):
        for j, r in enumerate(CREW):
            for i, ch in enumerate(r):
                if ch != '.':
                    out[sx + i, sy + j] = dict(PAINT, **wear)[ch]
    for i, j, ch in STROKE[POSE.get(p, 'rest')]:
        out[i, j] = PAINT[ch]
    return out


def wake(art, p):
    """The wake: how far each water pixel's reflection is pushed aside (whole pixels) and the steps of light on it.
    Every stroke sends out one flat ring from the stern, which widens and fades until the mirror has healed."""
    push, light = np.zeros((N, N)), np.zeros((N, N))
    for born in (5, 8, 11, 14, 17):
        age = p - born
        if not 0 <= age < 11:
            continue
        x, y = place(art, born)
        x, y = x + 13, y + 5
        r = 3.0 + 1.5 * age
        d = np.hypot((XX - x) / r, (YY - y) / (0.30 * r + 0.6))
        fall = 1 - age / 11
        push += np.where(d < 1.1, 2.4 * fall * np.where((YY // 2) % 2 == 0, 1, -1), 0)
        light += np.where(np.abs(d - 1) < 0.14, 2.6 * fall, 0) * (vn(XX, YY * 3, 3, born) > 0.35)
    return np.round(push).clip(-2, 2).astype(int), light


# ---- the swallows: hand-drawn, heading left; only ever mirrored

BIRDS = {'up': ['k....',
                'kk.kk',
                '.kkk.',
                '..k..'],
         'down': ['..kk.',
                  '.kkkk',
                  'kk...',
                  'k....'],
         'bank': ['....k',
                  '..kk.',
                  'kkkk.',
                  '...k.'],
         'far': ['k...',
                 '.kkk',
                 '..k.'],
         'far low': ['.kk.',
                     'k.kk']}
# dark violet against the sky, pale lilac against the shaded wall
INK, PALE = '#281C4E', '#B8A2CC'
# each bird's loop: middle, reach, laps a loop, its start, how uneven its speed is, and its poses
LOOPS = {True: [(28, 7, 3.6, 3, 2, 0.1, 0.3, 2, INK), (29, 18.5, 3, 3, 1, 0.6, 0.3, 4, INK), (43, 20, 5, 6, 1, 0.3, 0.4, 2, PALE)],
         False: [(26, 34, 5, 3, 1, 0.1, 0.4, 2, PALE), (42, 37, 4, 4, 1, 0.45, 0.4, 5, PALE)]}


def swallows(im, art, p):
    tau = 2 * np.pi
    for mx, my, rx, ry, laps, at, uneven, kind, ink in LOOPS[art]:
        def where(q):
            t = laps * q / BEATS + at
            t = t + uneven * np.sin(tau * t) / tau
            return mx + rx * np.sin(tau * t), my + ry * np.sin(2 * tau * t + 0.7 + kind) * 0.5 + 0.5 * ry * np.cos(tau * t)
        (x, y), (x1, y1) = where(p), where(p + 0.5)
        vx, vy = x1 - x, y1 - y
        beat3 = (p // 2 + kind) % 4
        pose = ('far', 'far low')[beat3 // 2] if kind != 5 else ('up', 'bank', 'down', 'bank')[beat3]
        rows = BIRDS[pose]
        for j, r in enumerate(rows):
            for i, ch in enumerate(r if vx < 0 else r[::-1]):
                if ch == 'k':
                    dot(im, int(round(x)) - 2 + i, int(round(y)) - 2 + j, ink)


# ---- the film

# short level ripples that lie on the water all the time: (row, from, to, steps of light)
RIPPLES = {True: [(47, 24, 29, 1), (50, 14, 22, 1), (55, 6, 15, 1), (58, 20, 28, 1.5), (61, 3, 10, 1), (60, 44, 52, 1),
                  (49, 35, 39, 1), (62, 30, 37, 1.5)],
           False: [(49, 9, 14, 1), (52, 5, 11, 1), (57, 2, 9, 1), (60, 8, 15, 1.5), (62, 46, 54, 1), (51, 27, 31, 1)]}
_STILL = {}


def frame_at(p, art):
    if art not in _STILL:
        im, river, wet, solid = still(art)
        if not art:
            cliff(im, river, wet)
        bar(im, river, wet, art)
        for y, a, b, s in RIPPLES[art]:
            river[y, a:b] += s
        _STILL[art] = im, river, wet
    base, river, wet = _STILL[art]
    im = base.copy()
    push, light = wake(art, p)
    col = np.clip(XX.astype(int) + push, 0, N - 1)
    row = YY.astype(int)
    col = np.where(wet[row, col], col, XX.astype(int))
    tone = river[row, col] + light
    im[wet] = colours('tx_elena_river', whole(tone))[wet]
    boat = canoe(p)
    x0, y0 = place(art, p)
    low = {}
    for i, j in boat:
        if j < len(HULL) and 0 <= i < len(HULL[0]):
            low[i] = max(low.get(i, -9), max(k for k in range(len(HULL)) if HULL[k][i] != '.'))
    for (i, j), c in sorted(boat.items(), key=lambda b: b[0][1]):          # its reflection, sunk into the river
        up = low.get(i, 9) - j
        if 0 <= up <= 7 and i in low:
            x, y = x0 + i + push[min(63, y0 + low[i] + 1), min(63, x0 + i)], y0 + low[i] + 1 + int(round(up * 0.7))
            if 0 <= x < N and y < N and wet[y, x]:
                dot(im, x, y, arr(c) * np.array([0.5, 0.55, 0.6]), 0.62 if up else 0.85)
    for (i, j), c in boat.items():
        dot(im, x0 + i, y0 + j, c)
    swallows(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'canyon')


if __name__ == '__main__':
    behind = {hexc(c) for c in film(False)[:, 5:24, 18:45].reshape(-1, 3)}       # every pixel the clock and date can meet
    assert min(pk.contrast(rgb(t), rgb(c)) for t in TEXT for c in behind) >= 4.5
    assert max(1.05 / pk.contrast((255, 255, 255), rgb(c)) - 0.05 for c in behind) <= TEXT_MAX_LUMA
    wall = {'the shaded wall, its lightest step behind the text': [(0, ramp('tx_elena_shade', 4)),
                                                                   (63, ramp('tx_elena_shade', 4))]}
    keep = {PAINT['Y'], PAINT['y'], WEAR[0]['t'], WEAR[1]['h']}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=wall, keep=keep)
    pk.finish(problems, code)
