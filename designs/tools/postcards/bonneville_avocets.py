"""bonneville-avocets: the Bonneville Salt Flats under a film of water, in the Utah series.

The picture. Early morning after rain. A perfectly still sheet of water a finger deep lies over the white salt and
doubles everything above it: a chain of blue desert mountains, and a great bank of cloud with pink and gold low down
in it, heaped up on the left and trailing away to the right. The horizon is one clear line; below it the same shapes
hang upside down, a step darker and softer, with a few thin level breaks. Near the viewer the water thins out and the
salt comes through: pale cracked plates with low raised edges in white, pink and lilac, of all sizes.

Something alive. Avocets wade on their own reflections: white birds with black bars on the wing, a rusty-apricot head
and neck, long blue-grey legs and a fine bill that curves up at its tip. Two are near, a pair is smaller and farther.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`), so there are 32 poses. One near
bird takes a few steps, lowers its bill and sweeps it from side to side, and a ring spreads over the mirror; the other
looks up. The first turns and walks back to where it stood. Meanwhile the cloud and its reflection drift together by
whole pixels and ease back, and the light on the mountains warms and cools.

The face. The horizon is at row 38 and the cloud, the mountains and the birds lie below row 28, under still sky. In the
art version the cloud fills the sky and the mirror holds all of it.

The ut_ ramps, the text pair and the limit of the sky behind it are those of the series' opener, delicate-arch-snow.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bonneville-avocets'
FRAMES, SPEED = 48, 200
META = {"title": "Salt Flats", "category": "nature",
        "description": "A film of still water turns the Bonneville Salt Flats into a mirror of cloud and blue mountains, "
                       "and avocets wade on their own reflections. #utah #avocet #pixelart"}
# the series' pair: a warm white clock and a honey-gold date
TEXT = ('#FFFAF0', '#FFD884')

# Ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # deep clean blue by day: 0-3 overhead, 5-8 down to a pale, clear horizon (never grey)
    'ut_sky': pk.make_ramp(['#0A1C5C', '#10348A', '#1C54B4', '#3C84D8', '#80B8F0', '#CCE4FA']),
    # morning cloud: violet-blue in shade, lilac, rose, peach, gold, cream
    'ut_salt_cloud': pk.make_ramp(['#5058B0', '#8078CC', '#B88CCC', '#F094AC', '#FFB690', '#FFDC9C', '#FFF4DC']),
    # the desert ranges: deep blue gullies to violet-blue, rose and apricot where the sun reaches
    'ut_salt_range': pk.make_ramp(['#142058', '#20327C', '#344CA4', '#5468BC', '#9480BC', '#E89898', '#FFC890']),
    # the same two in the water: softer, pinker and a step darker
    'ut_salt_cloud_low': pk.make_ramp(['#304096', '#4C52A8', '#725EAC', '#9A669E', '#BA7898', '#CC9098', '#DAAEAC']),
    'ut_salt_range_low': pk.make_ramp(['#1C2C74', '#26408E', '#3850A4', '#4C60B0', '#7470B4', '#B082A4', '#D49C9C']),
    # salt: lilac-blue cracks, lilac, pink, warm white
    'ut_salt_crust': pk.make_ramp(['#5460A8', '#7478C0', '#9890D0', '#BEA6D6', '#E0BAD2', '#F8D8D8', '#FFF4EA']),
})
SKY_TEXT_MAX = 4.4          # the highest step behind the text for 4.5:1


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)



HORIZON = {True: 33, False: 38}                                 # the last row above the water


def sky_stops(art):
    if art:
        return [(0, ramp('ut_sky', 1.4)), (12, ramp('ut_sky', 2.7)), (22, ramp('ut_sky', 4.6)), (33, ramp('ut_sky', 7.6)),
                (63, ramp('ut_sky', 8))]
    return [(0, ramp('ut_sky', 2.2)), (14, ramp('ut_sky', 3.6)), (25, ramp('ut_sky', 4.3)), (30, ramp('ut_sky', 6.0)), (38, ramp('ut_sky', 8.0)),
            (63, ramp('ut_sky', 8))]


# ---- the bank of cloud: billows back to front, (middle, row, half width), lit from the right

BILLOWS = {
    True: [(-5, 16.4, 5), (3, 17.4, 4), (14.4, 10.6, 6.4), (8.6, 15.4, 4.6), (21.4, 13.4, 4.2), (-1, 21, 6), (23.6, 18.4, 4.6),
           (15, 18.6, 7), (7, 22, 6), (29.4, 23.4, 3.6), (35.4, 19.8, 4.6), (40.2, 22.8, 3.4), (25, 24, 6), (33, 25, 5.4),
           (-3, 27, 7), (14, 26.6, 8), (44.6, 26, 2.8), (40, 27.6, 5), (51, 27.4, 3), (57.6, 28.2, 2.6), (66, 26.4, 4.5),
           (73, 26, 6), (4, 31, 8), (28, 30, 8), (50, 31, 6)],
    False: [(-7, 34, 6), (3, 33.5, 5), (12, 32, 4), (20, 33.5, 4.5), (28, 35, 4.5), (8, 36, 6), (36, 35.5, 3.6), (18, 37, 5),
            (44, 36.5, 3.4), (27, 38, 5), (52, 35.5, 3.6), (59, 33, 4.6), (67, 33.5, 5.4), (38, 38.5, 4), (49, 38.5, 4),
            (60, 37, 5), (73, 36, 6)]}
# two small loose puffs before the bank, over plain sky
PUFFS = {True: [(50, 12.6, 2.6), (53.5, 12.2, 3.2), (57.4, 13.0, 2.4)], False: []}
DEPTH = {True: 0.12, False: 0.10}                                # steps lost per row under the cloud's skyline
LIFT = {True: 13.0, False: 7.0}                                  # rows over which the warm colours lie low in the cloud
SHIFT = 5                                                        # the farthest it drifts, in pixels


def cloud(art):
    """The cloud's tone on a strip that begins SHIFT columns left of the panel: {on, step}."""
    w = N + 2 * SHIFT
    on, st = np.zeros((N, w), bool), np.zeros((N, w))
    yy, xx = np.mgrid[0:N, 0:w].astype(float)
    xx = xx - SHIFT
    h = HORIZON[art]
    for n, (cx, cy, r) in enumerate(BILLOWS[art] + PUFFS[art]):
        puff = n >= len(BILLOWS[art])
        dx, dy = (xx - cx) / r, (yy - cy) / (r * (0.62 if puff else 0.9))
        d = np.sqrt(dx * dx + dy * dy)
        m = d + 0.16 * (vn(xx, yy, 2.4, 11 + n) - 0.5) < 1
        if puff:
            m &= yy <= round(cy) + 1                             # a flat foot
        nz = np.sqrt(np.clip(1 - d * d, 0, 1))
        lit = 0.66 * dx - 0.60 * dy + 0.36 * nz
        s = lit + 0.2 * (vn(xx, yy, 3, 41) - 0.5)
        st = np.where(m, s, st)
        on |= m
    for x in range(1, w - 1):                                    # no lone pixel stands up from a crown
        for y in range(N):
            if on[y, x] and not on[y, x - 1] and not on[y, x + 1]:
                on[y, x] = False
    # each place lies some rows under the cloud's own skyline: the deeper, the more of the bank shades it
    crest = np.where(on.any(axis=0), np.argmax(on, axis=0), h)
    deep = np.clip(yy - crest, 0, 18)
    st = 5.4 + 5.0 * st * (1 - 0.035 * deep) - DEPTH[art] * deep
    # cream only on the crowns, gold and pink lower down
    top = 8.0 + 2.0 * np.clip((h - yy) / LIFT[art], 0, 1)
    return on, whole(np.clip(st, 1.6, top))


# ---- the mountains: a chain that runs off both edges, with no two summits alike

SUMMITS = {True: [(-5, 27.5), (5, 24.6), (14, 28.6), (22, 29.6), (31, 25.6), (39, 20.6), (47, 26.8), (56, 28.0), (63, 25.2),
                  (70, 27)],
           False: [(-4, 34.4), (5, 31.6), (13, 34.8), (21, 35.6), (30, 33.0), (38, 29.6), (46, 33.8), (54, 35.4), (61, 32.4),
                   (69, 34)]}
# a paler, farther chain that shows in the gaps
FAR = {True: [(-2, 29), (10, 27.4), (18, 26.2), (27, 28.6), (50, 27.6), (57, 26.2), (66, 29)],
       False: [(-2, 35), (10, 34), (17, 33.0), (26, 34.8), (50, 34.4), (56, 33.2), (66, 35)]}


def mountains(art):
    """Their mask, their tone, and how much each place can catch the sun. Each summit sends one crooked main ridge down
    toward us, sunlit on its right and blue on its left, with lesser spurs that start part-way down and slant away."""
    h, on, st = HORIZON[art], np.zeros((N, N), bool), np.zeros((N, N))
    sun = np.zeros((N, N))
    for x in range(N):
        back = np.interp(x, [p[0] for p in FAR[art]], [p[1] for p in FAR[art]]) + 1.2 * (float(vn(x, 0, 2.2, 14)) - 0.5)
        for y in range(int(round(back)), h + 1):
            on[y, x], st[y, x], sun[y, x] = True, 5.4, 0.4

        def crest(m):
            away = abs(x - m[0])
            rough = 1.7 * (float(vn(x, m[0], 1.9, 4)) - 0.45) if away >= 2 else 0
            return m[1] + away * (0.60 if x > m[0] else 0.78) + rough
        own = min(SUMMITS[art], key=crest)
        top = min(h - 1, int(round(crest(own))))
        for y in range(top, h + 1):
            down = y - own[1]
            lean = -0.55 if own[0] % 2 else 0.5                  # ridges slant to one side or the other, never upright
            ridge = own[0] + lean * down + 0.9 * math.sin(down * 1.1 + own[0])
            side = x + 0.5 - ridge
            if side >= 0:
                s, g = 6.2, 1.0
                if side > 2.2 + 0.25 * down:                     # past the first face: spurs that slant down to the right
                    v = float(vn((side - 1.1 * down) * 0.9, down * 0.25 + own[0], 2.2, 7))
                    s, g = (5.4, 0.9) if v > 0.60 else (2.2, 0.2) if v < 0.42 else (3.4, 0.5)
            else:
                v = float(vn((side + 1.0 * down) * 0.9, down * 0.25 + own[0], 2.2, 9))
                s, g = (1.2, 0.0) if v < 0.50 else (2.4, 0.1) if v < 0.70 else (3.6, 0.5)
            haze = float(ease((y - h + 3.5) / 4))                # paler toward the foot
            on[y, x], st[y, x], sun[y, x] = True, s + (4.2 - s) * 0.6 * haze, g * (1 - 0.6 * haze)
    return on, whole(st), sun


# ---- the salt

# rows of plates from near to far: the middle row, the width and the height of a plate
ROWS = [(65.5, 13, 5.6), (60.4, 11.5, 4.8), (56.0, 10, 4.0), (52.4, 8.6, 3.2), (49.6, 7.2, 2.5), (47.4, 6.2, 2.0)]


def crust(art):
    """The plates at the viewer's feet: {a raised edge, tone -1..1, the plate's own middle}. Uneven cells, large near by
    and small and flat farther off."""
    rng = np.random.RandomState(21 if art else 8)
    seeds = []
    for n, (y, w, t) in enumerate(ROWS):
        x = -w * rng.uniform(0.2, 0.9)
        while x < N + w:
            seeds.append((x, y + rng.uniform(-0.34, 0.34) * t, w * rng.uniform(0.8, 1.2), t, rng.uniform(-1, 1)))
            x += w * rng.uniform(0.72, 1.34)
    qx, qy = XX + 2.6 * (vn(XX, YY * 1.6, 4, 3) - 0.5), YY + 2.8 * (vn(XX, YY * 1.6, 4, 8) - 0.5)
    d = np.stack([np.hypot((qx - a) / w, (qy - b) / t) for a, b, w, t, _ in seeds])
    own = np.argmin(d, axis=0)
    edge = np.zeros((N, N), bool)
    edge[:-1] |= own[:-1] != own[1:]
    edge[:, :-1] |= own[:, :-1] != own[:, 1:]
    pick = lambda i: np.array([q[i] for q in seeds])[own]        # noqa: E731
    return edge, pick(4), pick(0), pick(1)


SHORE = {True: [(-1, 54.0), (7, 56.5), (15, 59.5), (24, 62), (33, 64), (42, 64), (50, 64), (57, 62), (64, 59)],
         False: [(-1, 56.4), (8, 58.4), (17, 60.0), (26, 62.2), (36, 63.8), (46, 63.6), (54, 61.6), (64, 58.0)]}


def salt(im, art, plates):
    """Whole plates stand out of the water near by; then plates just under it, half seen; then only their edges."""
    edge, tone, mx, my = plates
    line = lambda x: np.interp(x, [p[0] for p in SHORE[art]], [p[1] for p in SHORE[art]])       # noqa: E731
    up = 0.75 * (my - line(mx)) + 0.25 * (YY - line(XX)) + 1.2 * tone + 1.0 * (vn(XX, YY * 2, 4, 71) - 0.5)
    shade = np.roll(edge, 1, axis=0) & ~edge & (my > 57)         # a near plate's raised edge throws its shade toward us
    st = np.where(edge, np.where(my > 57, 9.4, 8.2), np.where(shade, 4.2, 5.9 + 1.1 * tone))
    c = colours('ut_salt_crust', whole(st))
    a = np.where(up > 0, 1.0, np.where(up > -3.2, np.where(edge, 0.62, 0.34), np.where(edge, 0.40 * np.clip(1 + (up + 3.2) / 6, 0, 1), 0)))
    a = np.where(YY > HORIZON[art] + 8, a, 0)
    im += (c - im) * a[..., None]


# ---- the mirror

WATER = np.array([0.84, 0.88, 0.97])                            # what the film of water leaves of the sky's colour
# thin level breaks, (row below the horizon, from, to, how light)
BREAKS = {True: [(2, 44, 63, .34), (5, 0, 9, .26), (10, 20, 33, .24), (15, 51, 63, .26), (19, 2, 12, .22)],
          False: [(2, 44, 63, .34), (5, 0, 8, .26), (9, 24, 35, .24), (14, 50, 63, .26)]}


def above(art, drift, sun):
    """The sky, the cloud drifted by some whole pixels and the mountains under some steps more of sun: (picture, the same
    in the water's softer colours)."""
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
    low = im * WATER
    on, st = (a[:, SHIFT - drift:SHIFT - drift + N] for a in part('cloud', art))
    im[on], low[on] = colours('ut_salt_cloud', st)[on], colours('ut_salt_cloud_low', st)[on]
    on, st, catch = part('mountains', art)
    st = np.minimum(st + sun * catch, 9.6)
    im[on], low[on] = colours('ut_salt_range', st)[on], colours('ut_salt_range_low', st)[on]
    return im, low


_PARTS = {}


def part(what, art):
    if (what, art) not in _PARTS:
        _PARTS[what, art] = {'cloud': cloud, 'mountains': mountains, 'crust': crust}[what](art)
    return _PARTS[what, art]


def world(art, drift, sun):
    """The whole still scene: what stands above the horizon, its mirror image, the far salt shore and the near plates."""
    h = HORIZON[art]
    im, low = above(art, drift, sun)
    for j in range(N - h - 1):
        row = low[max(0, h - j)]
        if j > 3:                                               # a little softer, farther from its foot
            side = 0.5 * (np.vstack([row[:1], row[:-1]]) + np.vstack([row[1:], row[-1:]]))
            row = 0.6 * row + 0.4 * side
        im[h + 1 + j] = row
    for j, x0, x1, a in BREAKS[art]:
        y = h + 1 + j
        for x in range(x0, x1 + 1):
            t = min(1, (x - x0 + 1) / 4 if x0 else 1, (x1 - x + 1) / 4 if x1 < 63 else 1)
            im[y, x] += (arr('#DCE4FF') - im[y, x]) * a * t
    shine = 0.5 + 0.45 * vn(XX[0], 0 * XX[0], 7, 90)             # dry salt far away: one fine line, brighter here and there
    im[h] += (arr('#F6D4DC') - im[h]) * shine[:, None]
    return im


# ---- the avocets, drawn facing right: o apricot, O its shade, w white, s white in shade, k black, b the bill, l the
# legs. The last row is where the feet meet the water.

INK = {'o': '#F08A4C', 'O': '#B8542E', 'w': '#FFF8F0', 's': '#C4C6EA', 'k': '#1A1838', 'b': '#1E2048', 'l': '#A4B8E4',
       'e': '#1A1838'}
BODY = ['..wwwwwoo.......',
        'kkkkkkwwoo......',
        '.swwwwkwoo......',
        '..skkkkww.......',
        '....swws........']
HEAD = ['........ooo.....',
        '.......ooeo....b',
        '.......oooobbbb.',
        '.......oO.......']
BENT = ['................',
        '................',
        '................',
        '...wwww.........',
        'kkkkwwww........',
        '.swwwkwwoo......',
        '..skkkkwwoo.....',
        '....swws.ooo....']
NEAR = {
    'stand': HEAD + BODY + ['.....l.l........', '.....l.l........', '.....l..l.......', '.....l..l.......'],
    'stride': HEAD + BODY + ['.....l.l........', '....l..l........', '....l...l.......', '...l....l.......'],
    'lift': HEAD + BODY + ['.....ll.........', '.....l.ll.......', '.....l..l.......', '.....l..........'],
    'nod': ['................'] * 2 + ['..........ooo...',
                                      '..wwww...ooeo...',
                                      'kkkkwwwooooobb..',
                                      '.swwwkwwooO...bb',
                                      '..skkkkwwo......',
                                      '....swws........',
                                      '.....ll.........',
                                      '.....l.l........', '.....l.l........', '.....l..l.......', '.....l..l.......'],
    # the sweep: the bill's tip in the water far, middle and near
    'far': BENT + ['.....l.l.oeoo...', '.....l.l..ooObb.', '.....l.l......bb', '.....l..l.......', '.....l..l.......'],
    'mid': BENT + ['.....l.l.oeoo...', '.....l.l..oooO..', '.....l.l....bb..', '.....l..l....bbb', '.....l..l.......'],
    'near': BENT + ['.....l.l.oeoo...', '.....l.l..ooo...', '.....l.l..Obb...', '.....l..l..b....', '.....l..l..bb...'],
    # side-on to us half-way through a turn: narrow, one wing bar on each flank
    'turn': ['.......ooo......',
             '.......oeob.....',
             '.......oooob....',
             '.......oO.......',
             '......wooo......',
             '.....kwwook.....',
             '.....kwwwwk.....',
             '......kwws......',
             '.......ws.......',
             '......l.l.......', '......l.l.......', '......l.l.......', '......l.l.......']}
SECOND = {
    'stand': ['.......ooo....',
              '......ooeo...b',
              '......ooobbbb.',
              '......oO......',
              '.wwwwwoo......',
              'kkkkkwwoo.....',
              '.swwwkww......',
              '..skkkw.......',
              '....l.l.......',
              '....l.l.......',
              '....l..l......'],
    'up': ['.......oo....b',
           '......ooeobbb.',
           '......ooob....',
           '......oo......',
           '.wwwwwoO......',
           'kkkkkwwoo.....',
           '.swwwkww......',
           '..skkkw.......',
           '....l.l.......',
           '....l.l.......',
           '....l..l......'],
    'peer': ['.......oo..bb.',
             '......oeobb...',
             '......ooo.....',
             '......oo......',
             '.wwwwwoO......',
             'kkkkkwwoo.....',
             '.swwwkww......',
             '..skkkw.......',
             '....l.l.......',
             '....l.l.......',
             '....l..l......']}
SMALL = {
    'stand': ['.....oo..b',
              '.....oobb.',
              '.....o....',
              'kwwwwo....',
              '.kkkww....',
              '..sww.....',
              '...l.l....',
              '...l.l....'],
    'sip': ['..........',
            '..........',
            'kwwww.....',
            '.kkkwoo...',
            '..swwooo..',
            '...l..oob.',
            '...l.l..bb',
            '...l.l....']}
TINY = {'stand': ['....oo.b',
                  '....obb.',
                  'kwwwo...',
                  '.kkww...',
                  '..l.l...',
                  '..l.l...']}


def lay(im, rows, x0, foot, left, water=False):
    """One bird, its feet on row `foot`; or its reflection, upside down below them in the water's softer colours. A
    small bird's is fainter and leaves out the bill, so that the two never join into one long-limbed figure."""
    wide = len(rows[0])
    a = 0.70 if wide > 10 else 0.42
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            y = foot + 1 + (len(rows) - 1 - j) if water else foot - (len(rows) - 1 - j)
            x = x0 + (wide - 1 - i if left else i)
            if water and wide <= 10 and ch == 'b':
                continue
            if ch in INK and 0 <= x < N and 0 <= y < N:
                c = arr(INK[ch])
                im[y, x] = im[y, x] * (1 - a) + c * WATER * 0.94 * a if water else c


# the walker's story, pose by pose: (drawing, pixels walked, has turned back)
STORY = (['stand'] * 3 + ['lift', 'stride', 'stand', 'lift', 'stride', 'stand'] + ['nod']
         + ['far', 'far', 'mid', 'near', 'near', 'mid', 'far', 'far', 'nod', 'stand', 'turn']
         + ['lift', 'stride', 'stand', 'lift', 'stride', 'stand'] + ['stand', 'turn'] + ['stand'] * 3)
STEPS = [0] * 3 + [1, 2, 3, 4, 5, 6] + [6] * 12 + [5, 4, 3, 2, 1, 0] + [0] * 5
BACK = range(21, 28)                                            # poses in which it walks home
assert len(STORY) == len(STEPS) == BEATS
# where each bird stands: (left column, row of its feet, faces left)
PLACE = {True: {'walker': (43, 53, True), 'second': (4, 46, False), 'small': (21, 43, True), 'far': (35, 39, False)},
         False: {'walker': (43, 56, True), 'second': (1, 50, False), 'small': (19, 48, True), 'far': (35, 43, False)}}


def birds(art, p):
    """Who stands where at pose p, from far to near: (drawing, left column, row of the feet, faces left)."""
    at = PLACE[art]
    x, foot, left = at['walker']
    up = 'peer' if 13 <= p <= 19 else 'up' if p in (12, 20) else 'stand'
    return [(TINY['stand'],) + at['far'],
            (SMALL['sip' if 24 <= p <= 28 else 'stand'],) + at['small'],
            (SECOND[up],) + at['second'],
            (NEAR[STORY[p]], x - STEPS[p], foot, left != (p in BACK))]


def rings(im, art, p):
    """Two low rings that open from the place where the bill stirs the water, and fade as they widen."""
    x, foot, _ = PLACE[art]['walker']
    cx, cy = x - STEPS[12] + 1.5, foot - 0.5
    for born in (11, 15):
        u = p - born
        if not 0 < u < 11:
            continue
        r = 1.2 + 1.25 * u
        e = np.hypot(XX - cx, (YY - cy) / 0.34)
        a = np.clip(1 - np.abs(e - r) / 1.25, 0, 1) * 0.62 * (1 - u / 11) * min(1, u / 2)
        a = np.where(YY > HORIZON[art] + 1, a, 0)
        im += (arr('#E4ECFF') - im) * a[..., None]


# the poses in which the cloud moves on by one pixel, and back: never with the walker's larger moves
OUT, HOME = (3, 11, 16), (23, 26, 30)


def drift(p):
    """How far the cloud has drifted at pose p, in whole pixels: slowly out to the right and back."""
    return sum(p >= q for q in OUT) - sum(p >= q for q in HOME)


def sunrise(p):
    """How many steps the sun lifts the mountains at pose p."""
    return 2.2 * float(ease((p - 4) / 10) * (1 - ease((p - 20) / 11)))


_WORLD = {}


def frame_at(p, art):
    key = (art, drift(p), round(sunrise(p) * 4) / 4)
    if key not in _WORLD:
        _WORLD[key] = world(*key)
    im = _WORLD[key].copy()
    flock = birds(art, p)
    for rows, x, foot, left in flock:
        lay(im, rows, x, foot, left, water=True)
    rings(im, art, p)
    salt(im, art, part('crust', art))
    for rows, x, foot, left in flock:
        lay(im, rows, x, foot, left)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'mirror')


if __name__ == '__main__':
    skies = {'morning': sky_stops(False)[:3]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
