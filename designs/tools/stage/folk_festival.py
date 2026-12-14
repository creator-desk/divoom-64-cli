"""folk-festival: Folk Festival, a spare of Music III: Summer Festival. A small folk festival in a field in the
golden late afternoon. One singer sits alone on a stool under a little hand-built stage of planks with a peaked
cream canvas roof, strumming an acoustic guitar, a harmonica in a wire holder round her neck and a mic on a stand
beside her. Strings of triangle bunting in many colours run from the roof's corners out across the field to an
old oak on one side and off over the hill on the other, and a row of bunting hangs along the eave. Before the
stage a meadow slopes down towards us: families sit on blankets, seen from behind, a few people stand, and a
child rides on a parent's shoulders. Behind the stage stand white bell tents and two round marquees, then
rolling hills under a pale sky with a few high clouds and a low sun over the hill on the right, which throws
long soft shadows to the left. At the back of the crowd, near us, a sheep that has wandered in from the next
field stands and listens.

The story, once a loop (48 frames on the shared beat of three, 32 moments): frame 0 shows the singer strumming
with her head tipped back and the child on the shoulders waving both arms. She strums and sways; the bunting
flutters in the breeze one triangle at a time; the crowd sways and two people clap over their heads. She bends
to the harmonica for a short solo, which shines in the sun; the sheep at the back lifts its head and bleats
along (one small open mouth), and three heads turn round to look at it. The solo ends, the sheep puts its head
down to graze as if nothing had happened, the heads turn back, and the strumming goes on to where the loop
began.

How it keeps calm: everything moves on the shared beat (two frames that may change, one that holds); the singer
moves on the beat's first frame and everyone else on its second, so no single step moves much of the panel.
The bunting flutters as a few drawn shapes, one triangle at a time, and nothing blinks. The face keeps the pale
sky still behind the clock and date (the dark pair): the stage's roof begins at row 28, and the bunting rises
above it only in the side columns. The art version raises a larger stage with a mast and a pennant into the
sky, its bunting sweeping across the whole sky, with the hills and the low sun beside the stage."""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import N, INK, rgb, hexc, mix, stops_colour  # noqa: E402

SLUG = 'folk-festival'
FRAMES = 48
SPEED = 200
STEPS = 32
META = {"title": "Folk Festival", "category": "creative",
        "description": "A singer with a guitar and a harmonica on a little bunting-covered stage in a field, "
                       "families listening on blankets in the golden afternoon, and a sheep joining in. "
                       "#music #folk #pixelart"}

# The clock and date in the dark pair, for a pale sky.
TEXT = ('#0A1840', '#5C0A38')

# A pale late-afternoon sky: soft blue at the top, warming to cream and gold over the hills.
SKY = [(0, '#A8CADF'), (10, '#B8D3E0'), (20, '#CCDBDA'), (26, '#E2DEC6'), (31, '#F4DAA8'), (38, '#FACB86')]
ART_SKY = [(0, '#A0C6DD'), (12, '#B6D2DF'), (21, '#CEDAD6'), (27, '#EADCBC'), (33, '#F8D49A'), (40, '#FCC67E')]


def tau(k):
    """The shared beat: two frames that may change, then one that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def lead(t):
    """The singer's clock: it moves on the beat's first frame (even moments)."""
    return t // 2


def rest(t):
    """Everyone else's clock: it moves on the beat's second frame (odd moments)."""
    return (t + 1) // 2


def col(h):
    return np.array(rgb(h), float) / 255.0


def hx(c):
    return hexc(np.clip(c, 0, 1) * 255)


YY, XX = np.mgrid[0:N, 0:N].astype(float)
CX, CY = XX + .5, YY + .5


def over(im, mask, c, a=1.0):
    m = (mask.astype(float) * a)[..., None]
    return im * (1 - m) + np.asarray(c) * m


def put(im, x, y, c, a=1.0):
    x, y = int(math.floor(x + .5)), int(math.floor(y + .5))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + (col(c) if isinstance(c, str) else np.asarray(c)) * a


def spr(im, rows, legend, x0, y0, flip=False):
    """Paint a character grid with its top left at (x0, y0); flip mirrors it."""
    w = max(len(r) for r in rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend and legend[ch] is not None:
                x = x0 + (w - 1 - i if flip else i)
                put(im, x, y0 + j, legend[ch])
    return im


def disc(x, y, r, squash=1.0):
    return np.hypot(CX - x, (CY - y) * squash) <= r


def poly(points):
    """A polygon's pixels (by their centres) as a mask."""
    m = np.zeros((N, N), bool)
    n = len(points)
    for i in range(n):
        (x0, y0), (x1, y1) = points[i], points[(i + 1) % n]
        if y0 == y1:
            continue
        hit = ((CY >= min(y0, y1)) & (CY < max(y0, y1)))
        xs = x0 + (CY - y0) * (x1 - x0) / (y1 - y0)
        m ^= hit & (CX < xs)
    return m


# ---- geometry of each version

G = {
    False: dict(peak=28, eave=32, roof_l=18, roof_r=45, post_l=20, post_r=42, deck=49, front=51,
                singer=(25, 35), hill=31),
    True: dict(peak=13, eave=21, roof_l=11, roof_r=52, post_l=13, post_r=48, deck=45, front=48,
               singer=(26, 25), hill=33),
}


def sky(art):
    stops = ART_SKY if art else SKY
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = col(stops_colour(stops, y))
    return im


SUN = {False: (58.5, 21.0, 3.6), True: (58.5, 25.0, 4.0)}


def sun(im, art):
    """A low sun over the hill on the right, in a soft gold glow."""
    x, y, r = SUN[art]
    d = np.hypot(CX - x, CY - y)
    halo = np.clip(1 - (d - r) / (11 if art else 7), 0, 1) ** 2
    im = im * (1 - .55 * halo[..., None]) + col('#FFE6A6') * .55 * halo[..., None]
    im = over(im, d <= r + .2, col('#FFE9A8'))
    im = over(im, d <= r - 1.0, col('#FFF7DA'))
    return im


def clouds(im, art):
    """A few thin high clouds: long soft streaks, cream with a gold underside. On the face they keep off the
    clock's sky."""
    streaks = [(2, 6, 9, 1), (55, 8, 9, 0), (0, 15, 7, 0)] if not art else \
        [(6, 5, 16, 1), (40, 3, 14, 0), (24, 14, 12, 1), (50, 17, 10, 0), (2, 22, 9, 0)]
    for x0, y0, ln, kind in streaks:
        for i in range(ln):
            x = x0 + i
            u = i / max(1, ln - 1)
            a = math.sin(math.pi * u) ** .6
            dy = 0 if kind == 0 else (1 if u > .6 else 0)
            if not art and 10 <= x <= 54:
                continue
            put(im, x, y0 + dy, '#F6F2E6', .75 * a)
            if .2 < u < .85:
                put(im, x + 1, y0 + dy + 1, '#F4DCB0', .55 * a)
    return im


def hills(im, art):
    """Rolling hills: a far blue-green range, then nearer gold-green ones, the right one high under the sun."""
    g = G[art]
    h = g['hill']
    far = h - 1 + 1.6 * np.sin(CX / 9.0 + 1.2) + 1.0 * np.sin(CX / 4.3)
    near = h + 3 + 2.2 * np.sin(CX / 13.0 + 3.6) + .8 * np.sin(CX / 5.1 + 1)
    if not art:
        near = np.minimum(near, 25 + ((CX - 64) / 9.0) ** 2)            # the high hill under the sun
        far = np.maximum(far, 28.5)                                     # the clock's sky stays still above
        near = np.where((CX > 9.5) & (CX < 55.5), np.maximum(near, 28.5), near)
    else:
        near = np.minimum(near, 33 + ((CX - 66) / 8.0) ** 2)
    farm = CY >= far
    im = over(im, farm, col('#C4BE9A'))
    im = over(im, farm & (CY >= far + 2), col('#B2B48A'))
    nm = CY >= near
    shade = np.clip((CY - near) / 6.0, 0, 1)
    c1, c2 = col('#C2BC62'), col('#A0AA50')
    im = np.where(nm[..., None], c1 * (1 - shade[..., None]) + c2 * shade[..., None], im)
    # the sun's light along the hills' crest on the right
    edge = nm & (CY < near + 1.0) & (CX > 40)
    im = over(im, edge, col('#DCD484'), .8)
    return im


def meadow(im, art):
    """The meadow sloping down towards us: gold-green, lighter in the sun far off, greener close by."""
    g = G[art]
    top = g['hill'] + (7 if not art else 9)
    rng = np.random.RandomState(4)
    base = np.clip((CY - top) / (N - top), 0, 1)
    c_far, c_near = col('#C4BE5E'), col('#86A046')
    m = CY >= top + 1.2 * np.sin(CX / 11.0)
    shade = c_far * (1 - base[..., None]) + c_near * base[..., None]
    noise = (rng.rand(N, N) - .5) * .035
    im = np.where(m[..., None], np.clip(shade + noise[..., None], 0, 1), im)
    # tufts of grass: short darker strokes and a few flowers, still
    for i in range(60 if art else 45):
        x, y = rng.randint(0, N), rng.randint(int(top) + 3, N)
        put(im, x, y, '#5E7A34', .35 + .3 * (y - top) / (N - top))
    for i in range(14):
        x, y = rng.randint(0, N), rng.randint(int(top) + 4, N)
        put(im, x, y, ['#FFF6E0', '#F8D85A', '#F2A0B8'][i % 3], .8)
    return im


def far_trees(im, art):
    """A couple of small trees far off on the hills, still."""
    spots = [(13, 29, 2.2), (52, 30, 1.8)] if not art else [(6, 31, 2.4), (44, 31, 2.0)]
    for x, y, r in spots:
        m = disc(x, y, r, 1.1)
        im = over(im, m, col('#6E8048'))
        im = over(im, m & disc(x + .8, y - .6, r * .7, 1.1), col('#98A45C'))
        im = over(im, (CX > x - .5) & (CX < x + .5) & (CY > y + r - .5) & (CY < y + r + 2), col('#6A5A44'))
    return im


def oak(im, art):
    """An old oak on the left, lit from the right, its crown in a few soft billows."""
    if art:
        x0, y0, s = 2.0, 23.0, 1.0
    else:
        x0, y0, s = 2.0, 20.0, 1.0
    trunk = (CX > x0 + 1) & (CX < x0 + 4) & (CY > y0 + 9) & (CY < y0 + 19)
    im = over(im, trunk, col('#5A4030'))
    im = over(im, trunk & (CX > x0 + 3), col('#8A6440'))
    blobs = [(x0 - 1, y0 + 3, 5.2), (x0 + 5, y0 + 1, 5.0), (x0 + 3, y0 + 7, 5.4), (x0 + 8, y0 + 6, 4.0),
             (x0 - 2, y0 + 8, 4.0)]
    for i, (bx, by, r) in enumerate(blobs):
        m = disc(bx, by, r * s, 1.1)
        im = over(im, m, col('#4E6E36'))
        lit = m & ~disc(bx + 1.6, by + 1.2, r * s, 1.1)
        im = over(im, m & disc(bx + 1.2, by - 1.0, r * s * .78, 1.1), col('#6A8A40'))
        im = over(im, lit & (CX > bx), col('#A8B860'), .9)
    return im


# ---- tents and marquees behind the stage

CANVAS, CANVAS_LT, CANVAS_SH, CANVAS_DK = col('#EEE2C4'), col('#FFF4D6'), col('#C6B28E'), col('#8E7A62')


def bell_tent(im, x, y, w, h):
    """A bell tent: a cone of canvas on a short wall, lit on the right, a dark open door."""
    cx = x + w / 2
    wall = 2 if w >= 9 else 1
    roof = poly([(cx, y), (x + w + .3, y + h - wall), (x - .3, y + h - wall)])
    walls = (CX > x) & (CX < x + w) & (CY >= y + h - wall) & (CY < y + h)
    m = roof | walls
    im = over(im, m, CANVAS)
    im = over(im, m & (CX < cx - .5), CANVAS_SH)
    im = over(im, roof & (CX > cx + w * .2), CANVAS_LT)
    door = poly([(cx - 1.4, y + h), (cx - .5, y + h - wall - 2.2), (cx + .6, y + h)])
    im = over(im, door, col('#6E5644'))
    put(im, cx - .5, y - 1, '#7A6050')
    return im


def marquee(im, x, y, w, h, trim):
    """A round marquee: a tall cone of canvas on a pole, a scalloped valance in one plain colour, its side
    panels tied back so the shade inside shows."""
    cx = x + w / 2
    rh = max(4, h // 2 + 1)
    roof = poly([(cx, y - 1), (x + w + .4, y + rh), (x - .4, y + rh)])
    im = over(im, roof, CANVAS)
    im = over(im, roof & (CX < cx - .5), CANVAS_SH)
    im = over(im, roof & (CX > cx + w * .12), CANVAS_LT)
    walls = (CX > x) & (CX < x + w) & (CY > y + rh) & (CY < y + h)
    im = over(im, walls, CANVAS)
    im = over(im, walls & (CX < x + 2), CANVAS_SH)
    door = (CX > cx - 2.2) & (CX < cx + 2.2) & (CY > y + rh + 1) & (CY < y + h)
    im = over(im, door, col('#6E5644'))
    im = over(im, door & (CY > y + h - 2), col('#58463A'))
    for xx in range(int(x), int(x + w) + 1):
        put(im, xx, y + rh, trim)
        if (xx - int(x)) % 2 == 0:
            put(im, xx, y + rh + 1, trim)
    put(im, cx - .5, y - 2, '#7A6050')
    return im


def camp(im, art):
    if art:
        im = marquee(im, 0, 31, 12, 8, '#6E9AC8')
        im = bell_tent(im, 11, 34, 8, 6)
        im = bell_tent(im, 47, 34, 8, 6)
        im = marquee(im, 54, 34, 11, 7, '#C86A5A')
    else:
        im = bell_tent(im, 8, 32, 9, 7)
        im = bell_tent(im, 1, 35, 8, 6)
        im = marquee(im, 46, 31, 12, 8, '#6E9AC8')
        im = bell_tent(im, 56, 34, 8, 6)
    return im


# ---- the stage

WOOD, WOOD_LT, WOOD_SH, WOOD_DK = col('#A87448'), col('#E2B070'), col('#8A5E3C'), col('#5A3C2A')
ROOF, ROOF_LT, ROOF_SH, ROOF_DK = col('#C65A40'), col('#E47E56'), col('#9A4034'), col('#6E2C2A')


def stage(im, art):
    """The little stage: a peaked canvas roof on two posts, a back wall of planks in shade, a plank deck."""
    g = G[art]
    cx = (g['roof_l'] + g['roof_r'] + 1) / 2
    pl, pr, eave, deck = g['post_l'], g['post_r'], g['eave'], g['deck']
    # the backdrop: a hanging cloth of faded indigo in the roof's shade, soft folds, warmer at the foot
    back = (CX > pl) & (CX < pr + 2) & (CY > eave) & (CY < deck)
    fold = .5 + .5 * np.sin((CX - pl) * (2 * math.pi / (5 if not art else 7)))
    low = np.clip((CY - eave) / max(1, deck - eave), 0, 1)
    cloth = col('#34466E') * (1 - .12 * fold[..., None]) * (1 - .1 * low[..., None]) + col('#6A4A3A') * .12 * low[..., None]
    im = np.where(back[..., None], cloth, im)
    # posts, lit on their right
    for p in (pl, pr):
        w = 2 if not art else 3
        m = (CX > p) & (CX < p + w) & (CY > eave - 1) & (CY < deck + 1)
        im = over(im, m, WOOD)
        im = over(im, m & (CX > p + w - 1), WOOD_LT)
    # the stage's long shadow, thrown left across the grass by the low sun
    for y in range(deck - 1, g['front'] + 3):
        for x in range(g['roof_l'] - 14, g['roof_l'] + 2):
            u = (g['roof_l'] + 2 - x) / 16
            put(im, x, y + (1 if u > .5 else 0), '#4C6A2E', .42 * (1 - u) ** .7)
    # the deck: a lit edge, then plank ends
    for x in range(g['roof_l'] + 1, g['roof_r']):
        put(im, x, deck, WOOD_LT)
        put(im, x, deck + 1, WOOD)
        for y in range(deck + 2, g['front'] + 1):
            put(im, x, y, WOOD_SH if (x - g['roof_l']) % 4 else WOOD_DK)
        put(im, x, g['front'] + 1, '#4E5A2A')
    # the roof: the gable of a cream canvas roof, its right slope in the sun
    peak, l, r = g['peak'], g['roof_l'], g['roof_r']
    roof = poly([(cx, peak - .2), (r + .6, eave + 1), (l - .6, eave + 1)])
    im = over(im, roof, ROOF)
    im = over(im, roof & (CX > cx + .5), ROOF_LT)
    im = over(im, roof & (CX < cx - (r - l) * .28), ROOF_SH)
    # seams down the canvas, each starting where the roof is wide enough to hold it
    for f in (-.32, .32) if not art else (-.36, -.12, .12, .36):
        sx = cx + f * (r - l)
        for y in range(peak + 1, eave + 1):
            if abs(f) < (y - peak) / max(1, eave - peak) / 2:
                put(im, sx, y, ROOF_SH if f < 0 else ROOF, .6)
    # the valance: a scalloped hem along the eave
    for x in range(l, r + 1):
        put(im, x, eave + 1, ROOF_DK if x < cx else ROOF_SH)
        if (x - l) % 3 != 2:
            put(im, x, eave + 2, ROOF_SH if x < cx else ROOF)
    if art:   # a mast on the peak with a plain pennant
        for y in range(4, peak + 1):
            put(im, cx - .5, y, '#6E4A32')
        for j, w in enumerate((5, 4, 3, 2, 1)):
            for i in range(w):
                put(im, cx + .5 + i, 4 + j - 0, '#E0503C' if j < 4 else '#B83A2E')
    return im


# ---- bunting: triangles on sagging strings

PENNANTS = ['#E0483A', '#F4C230', '#3E7CD0', '#48AA58', '#F07AA8', '#F28C34', '#2AB0AC', '#FBF6EA']


def strand(a, b, sag):
    """A sagging string from a to b: its pixels in order of x."""
    (xa, ya), (xb, yb) = a, b
    pts = []
    n = int(abs(xb - xa) * 2) + 1
    for i in range(n + 1):
        u = i / n
        x = xa + (xb - xa) * u
        y = ya + (yb - ya) * u + 4 * sag * u * (1 - u)
        p = (int(math.floor(x + .5)), int(math.floor(y + .5)))
        if not pts or pts[-1] != p:
            pts.append(p)
    return pts


def strands(art):
    """Each string: (from, to, sag, colour offset)."""
    g = G[art]
    if art:
        top = ((G[True]['roof_l'] + G[True]['roof_r'] + 1) / 2 - .5, 5)
        return [(top, (-1, 9), 5, 0), (top, (64, 9), 5, 3),
                (top, (-1, 19), 3, 5), (top, (64, 19), 3, 1),
                ((g['roof_l'], g['eave'] + 1), (-1, 31), 2, 2)]
    return [((g['roof_l'], g['eave'] + 1), (4, 24), 3, 0), ((g['roof_l'], g['eave'] + 1), (3, 30), 1.2, 4),
            ((g['roof_r'], g['eave'] + 1), (64, 25), 3, 2), ((g['roof_r'], g['eave'] + 1), (64, 31), 1.2, 6)]


def flags_on(pts, gap=4, skip=1):
    """Where the pennants hang on a string: every `gap` pixels along it."""
    return [p for i, p in enumerate(pts) if i >= skip and (i - skip) % gap == 0]


def pennant(im, x, y, c, flap):
    """A triangle hung below (x, y): three across, then its tip. flap: -1 or 1 swings the tip in the breeze."""
    cc = col(c)
    dark = cc * .78
    put(im, x - 1, y + 1, cc)
    put(im, x, y + 1, cc)
    put(im, x + 1, y + 1, dark)
    put(im, x + flap, y + 2, dark if flap >= 0 else cc)
    if flap:                                  # caught by the breeze: the tip swings out and the corner lifts
        put(im, x + 2 * flap, y + 1, dark)
        put(im, x + 2 * flap, y + 2, dark)
    return im


def all_pennants(art):
    """Every pennant: (x, y, colour) on the strings and along the eave."""
    out = []
    for a, b, sag, off in strands(art):
        pts = strand(a, b, sag)
        if a[0] > b[0]:
            pts = pts[::-1]
        for i, (x, y) in enumerate(flags_on(pts, gap=4 if not art else 5, skip=2)):
            out.append((x, y, PENNANTS[(i + off) % len(PENNANTS)]))
    g = G[art]
    for i, x in enumerate(range(g['roof_l'] + 2, g['roof_r'] - 1, 3)):
        out.append((x, g['eave'] + 2, PENNANTS[(i + 3) % len(PENNANTS)]))
    return out


def may_flutter(x, y, art):
    return art or not (9 <= x <= 55 and y <= 28)


def bunting(im, t, art):
    for a, b, sag, off in strands(art):
        for x, y in strand(a, b, sag):
            put(im, x, y, '#8A7460', .85)
    flags = all_pennants(art)
    movers = [i for i, (x, y, c) in enumerate(flags) if may_flutter(x, y, art)]
    # one triangle at a time, a different one each beat, wandering along the strings, swinging for one beat
    hop = next(h for h in (11, 13, 17, 19) if math.gcd(h, len(movers)) == 1)
    active = movers[(rest(t) * hop) % len(movers)]
    for i, (x, y, c) in enumerate(flags):
        im = pennant(im, x, y, c, 1 if i == active else 0)
    return im


# ---- the singer: a woman with long dark hair, a cream blouse and a teal skirt, on a stool, an acoustic guitar
# across her lap, a harmonica in a wire holder round her neck, a mic on a stand to her right (our left)

SING = {'h': '#2A1A18', 'H': '#7A4A34', 's': '#C68458', 'S': '#94583A', 'e': '#1E120E', 'c': '#7A4430',
        'm': '#5A1A1C', 'M': '#9A4E3A', 'w': '#F4ECDA', 'W': '#C6B8A2', 'd': '#2A7672', 'D': '#1A4E4C',
        'k': '#4A2C20', 'g': '#E6AC5C', 'G': '#8E5626', 'o': '#2A160E', 'n': '#8A5630', 'p': '#4A2C1E',
        'a': '#8A90A0', 'A': '#FFFFFF', 'r': '#8C8E9A', 't': '#6E4A32', 'b': '#6A4428'}

# The head, from its top row: level and singing towards the mic, tipped back, or bent to the harmonica.
HEADS = {
    False: {
        'sing': (0, ['....hhhh...',
                     '...hhhhhH..',
                     '...hesesH..',
                     '...hSsssh..',
                     '...hmmssh..',
                     '...raAar...']),
        'hum': (0, ['....hhhh...',
                    '...hhhhhH..',
                    '...hesesH..',
                    '...hSsssh..',
                    '...hMMssh..',
                    '...raAar...']),
        'back': (-1, ['....hhhh...',
                      '...hhhhhH..',
                      '...hcscsH..',
                      '...hSsssh..',
                      '...hsmmsh..',
                      '...h.Ss.H..',
                      '...raAar...']),
        'harp': (1, ['....hhhh...',
                     '...hhhhhH..',
                     '...hhhhhH..',
                     '...hcscsH..',
                     '...raaAr...']),
    },
}

BODY = {
    False: ['...hWwwwh......',
            '..WWwwwwwW.....',
            '..WwwwwwwwW....',
            '..W.wwwwwwW....',
            '...wwwwwwww....',
            '...dddddddd....',
            '..DdddddddD....',
            '.t.kk..kk.t....'],
}


def guitar(im, x0, y0):
    """The face's acoustic guitar across her lap: a honey top with a dark rim, the sound hole, a bridge, the neck
    rising to her left hand and the head beyond it."""
    body = [(2, 8), (3, 8), (4, 8), (5, 8),
            (1, 9), (2, 9), (3, 9), (4, 9), (5, 9), (6, 9), (7, 9),
            (1, 10), (2, 10), (3, 10), (4, 10), (5, 10), (6, 10), (7, 10),
            (1, 11), (2, 11), (3, 11), (4, 11), (5, 11), (6, 11),
            (2, 12), (3, 12), (4, 12), (5, 12)]
    hole, bridge = [(5, 10)], [(3, 11)]
    neck = [(8, 9), (9, 9), (10, 8), (11, 8), (12, 7)]
    head = [(13, 6), (13, 7), (14, 6)]
    cells = set(body)
    for x, y in body:
        edge = any((x + dx, y + dy) not in cells for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)))
        put(im, x0 + x, y0 + y, SING['G'] if edge and (y >= 10 or x < 4) else SING['g'])
    for x, y in hole:
        put(im, x0 + x, y0 + y, SING['o'])
    for x, y in bridge:
        put(im, x0 + x, y0 + y, SING['b'])
    for x, y in neck:
        put(im, x0 + x, y0 + y, SING['n'])
    for x, y in head:
        put(im, x0 + x, y0 + y, SING['p'])
    return im


STRUM = {False: {'up': [(3, 9, 's'), (4, 9, 's'), (5, 9, 'S')], 'down': [(3, 10, 's'), (4, 11, 's'), (5, 11, 'S')]}}
FRET = {False: [(10, 7, 's'), (11, 7, 's')]}


def mic(im, x0, y0, art):
    """A mic on a stand beside her, our side of her right shoulder: an upright pole on three feet and a short boom."""
    if not art:
        for y in range(y0 + 5, y0 + 14):
            put(im, x0 - 1, y, '#3A3440')
        for dx in (-2, 0):
            put(im, x0 + dx, y0 + 13, '#3A3440')
        put(im, x0 - 1, y0 + 4, '#3A3440')
        put(im, x0, y0 + 4, '#5A5662')
        put(im, x0 + 1, y0 + 4, '#26222C')
        put(im, x0 + 1, y0 + 3, '#8E8A98')
    else:
        for y in range(y0 + 6, y0 + 20):
            put(im, x0 - 3, y, '#4A4452')
            put(im, x0 - 2, y, '#7A7486', .6)
        for dx in (-5, -4, -2, -1):
            put(im, x0 + dx, y0 + 19, '#4A4452')
        for x, y, c in ((-3, 5, '#4A4452'), (-2, 5, '#4A4452'), (-1, 4, '#4A4452'), (0, 4, '#26222C'),
                        (1, 4, '#26222C'), (0, 3, '#9A96A4'), (1, 3, '#B8B4C2')):
            put(im, x0 + x, y0 + y, c)
    return im


def singer_pose(t):
    """(head, strum, sway) at moment t: strumming with her head back, then singing to the mic, the harmonica solo,
    and back. She moves on the beat's first frame."""
    b = lead(t)                         # 0..15
    strum = 'down' if b % 2 == 0 else 'up'
    if b < 3 or b >= 13:
        head = 'back'
    elif b < 6 or 10 <= b < 13:
        head = 'sing' if b % 2 == 0 else 'hum'
    else:
        head = 'harp'
    sway = 1 if head in ('sing', 'hum') and b % 4 >= 2 else 0
    return head, strum, sway


def seg(x0, y0, x1, y1, r):
    """Pixels within r of a segment, as a mask."""
    dx, dy = x1 - x0, y1 - y0
    u = np.clip(((CX - x0) * dx + (CY - y0) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(CX - (x0 + u * dx), CY - (y0 + u * dy)) <= r


def ell(x, y, rx, ry):
    return ((CX - x) / rx) ** 2 + ((CY - y) / ry) ** 2 <= 1.0


def edge_of(m, side):
    """The pixels of a mask with no neighbour of the mask towards `side` (dx, dy)."""
    return m & ~np.roll(np.roll(m, -side[1], 0), -side[0], 1)


def singer_big(im, t, x0, y0):
    """The singer in the art version, drawn from shapes: (x0, y0) is the top left of her head's box."""
    head, strum, sway = singer_pose(t)
    C = {k: col(v) for k, v in SING.items()}
    X = lambda v: x0 + v
    Y = lambda v: y0 + v
    # the stool and her boots, then the skirt over her knees
    for sx in (0.5, 11.5):
        im = over(im, seg(X(sx), Y(16.5), X(sx), Y(19.5), .5), C['t'])
    for bx in (3.0, 8.0):
        im = over(im, (CX > X(bx)) & (CX < X(bx + 2.2)) & (CY > Y(17.5)) & (CY < Y(20)), C['k'])
    lap = poly([(X(.6), Y(14.2)), (X(11.6), Y(14.2)), (X(11.6), Y(18)), (X(.6), Y(18))])
    im = over(im, lap, C['d'])
    im = over(im, lap & (CY > Y(17)), C['D'])
    # the torso in a cream blouse, its left side in shade, her rim lit on the right
    torso = poly([(X(1.6), Y(8.4)), (X(9.6), Y(8.4)), (X(9.2), Y(14.5)), (X(2.2), Y(14.5))])
    im = over(im, torso, C['w'])
    im = over(im, torso & (CX < X(3.6)), C['W'])
    # her left arm, reaching to the neck (our right): sleeve to the elbow, then the forearm
    im = over(im, seg(X(9.2), Y(9.3), X(11.2), Y(12.4), .75), C['w'])
    im = over(im, seg(X(11.4), Y(12.6), X(14.6), Y(11.0), .6), C['s'])
    # the guitar: lower and upper bouts with a waist, a dark rim, a lit edge towards the sun, sound hole, bridge
    lower = ell(X(4.3), Y(15.5), 4.6, 3.1)
    upper = ell(X(9.0), Y(14.1), 2.9, 2.3)
    body = lower | upper
    im = over(im, body, C['g'])
    rim = body & (edge_of(body, (0, 1)) | edge_of(body, (-1, 0)) | edge_of(body, (0, -1)) | edge_of(body, (1, 0)))
    im = over(im, rim, C['G'])
    im = over(im, rim & (edge_of(body, (0, -1))) & (CX > X(5.5)), col('#F6CC84'))
    im = over(im, (CX > X(8)) & (CX < X(10)) & (CY > Y(13.5)) & (CY < Y(15.5)), C['o'])
    im = over(im, seg(X(2.6), Y(16.2), X(4.4), Y(16.2), .5), C['b'])
    im = over(im, seg(X(11.6), Y(13.4), X(18.0), Y(10.6), .55), C['n'])
    im = over(im, seg(X(18.4), Y(10.4), X(20.0), Y(9.8), .7), C['p'])
    # the fretting hand over the neck
    im = over(im, disc(X(15.3), Y(10.9), .8), C['s'])
    # the strumming arm: the sleeve down from her shoulder, the forearm across to the sound hole
    im = over(im, seg(X(2.0), Y(9.2), X(1.0), Y(12.2), .8), C['w'])
    im = over(im, seg(X(2.0), Y(9.2), X(1.0), Y(12.2), .8) & (CX < X(1.6)), C['W'])
    hand = (X(7.6), Y(12.6)) if strum == 'up' else (X(7.8), Y(15.9))
    im = over(im, seg(X(1.2), Y(12.6), hand[0] - .8, hand[1], .55), C['s'])
    im = over(im, disc(hand[0], hand[1], .75), C['s'])
    im = over(im, disc(hand[0] + .4, hand[1] + .5, .5), C['S'])
    # the head: long dark hair, the face turned a little to the mic, tipped back, or bent to the harmonica
    hx_, hy_ = X(5.6 + sway), Y(3.9 + {'back': -.6, 'harp': .9}.get(head, 0))
    locks = (CY > hy_) & (CY < Y(10.4)) & (((CX > hx_ - 4.3) & (CX < hx_ - 2.0)) | ((CX > hx_ + 2.0) & (CX < hx_ + 4.3)))
    hair = ell(hx_, hy_ - .2, 4.1, 4.1) | locks
    im = over(im, hair, C['h'])
    im = over(im, hair & edge_of(hair, (1, 0)), C['H'])
    top = {'back': .9, 'sing': .3, 'hum': .3, 'harp': 1.7}[head]
    face = ell(hx_, hy_ + .8, 2.9, 3.2) & (CY > hy_ - 2.3 + top)
    im = over(im, face, C['s'])
    im = over(im, face & (CX < hx_ - 1.6), C['S'])
    fx, fy = int(math.floor(hx_)), int(math.floor(hy_ + .8))
    if head in ('sing', 'hum'):
        put(im, fx - 2, fy - 1, C['e'])
        put(im, fx, fy - 1, C['e'])
        put(im, fx - 2, fy + 1 + 0, C['M'] if head == 'hum' else C['m'])
        put(im, fx - 1, fy + 1 + 0, C['M'] if head == 'hum' else C['m'])
    elif head == 'back':
        for ex in (fx - 2, fx - 1, fx + 1, fx + 2):
            put(im, ex, fy - 1, '#5A3020')
        put(im, fx - 1, fy + 1, C['m'])
        put(im, fx, fy + 1, C['m'])
        put(im, fx - 1, fy + 2, mix(SING['m'], SING['s'], .5))
        put(im, fx, fy + 2, mix(SING['m'], SING['s'], .5))
    else:
        for ex in (fx - 2, fx - 1, fx + 1, fx + 2):
            put(im, ex, fy, '#5A3020')
    # the harmonica in its wire holder: low at her collar while she sings, at her lips in the solo, where it
    # catches the sun with one glint at its end
    hy2 = fy + 2 if head == 'harp' else fy + (4 if head == 'back' else 3)
    steel = ['#9AA0AE', '#868C9C', '#767C8C', '#646A7A'] if head == 'harp' else ['#7E8494'] * 4
    for i in range(-2, 2):
        put(im, fx + i, hy2, steel[i + 2])
    for wx in (fx - 3, fx + 2):
        for wy in range(hy2, min(hy2 + 3, y0 + 9)):
            put(im, wx, wy, C['r'], .8)
    if head == 'harp':
        put(im, fx - 2, hy2, '#FFFFFF')
    return im


def singer(im, t, art):
    g = G[art]
    x0, y0 = g['singer']
    im = mic(im, x0, y0, art)
    if art:
        return singer_big(im, t, x0, y0)
    head, strum, sway = singer_pose(t)
    im = spr(im, BODY[art], SING, x0, y0 + 6)
    im = guitar(im, x0, y0)
    for x, y, c in FRET[art]:
        put(im, x0 + x, y0 + y, SING[c])
    for x, y, c in STRUM[art][strum]:
        put(im, x0 + x, y0 + y, SING[c])
    dy, rows = HEADS[art][head]
    im = spr(im, rows, SING, x0 + sway, y0 + dy)
    if head == 'harp':                              # the harmonica catches the sun during the solo
        put(im, x0 + sway + 5, y0 + dy + 4, '#FFFFFF')
    return im


# ---- the crowd: families on blankets seen from behind, a few standing, a child on a parent's shoulders

# Heads seen from behind (hair, ears) and turned to look back over the left shoulder (an eye and a cheek).
HEAD_BACK = {
    'S': ['.hhh.', 'shhHs', '.SsS.'],
    'M': ['.hhhh.', '.hhhhH', 'shhhHs', '..sS..'],
    'L': ['..hhh..', '.hhhhH.', '.hhhhH.', 'shhhhHs', '..sSs..'],
}
HEAD_TURN = {
    'S': ['.hhh.', 'eshHs', '.sS..'],
    'M': ['.hhhh.', '.shhhH', 'seshHs', '.Ms...'],
    'L': ['..hhh..', '.hhhhH.', '.eshhH.', 'ssshhHs', '.Ms....'],
}
BODY_BACK = {
    'S': ['ccccC', 'ccccC'],
    'M': ['ccccCC', 'cccccC', 'cccccC'],
    'L': ['.cccccC.'[:7], 'cccccCC', 'cccccCC', 'cccccCC', 'cccccCC'],
}
SKINS = [('#F0C29C', '#C48A68'), ('#B07048', '#825034'), ('#8C5636', '#643C26'), ('#D8A27A', '#A8724E'),
         ('#6E4230', '#4E2C20')]
HAIRS = [('#2A1C18', '#6A4434'), ('#6A4428', '#A8784A'), ('#C8A050', '#F0D088'), ('#1A1418', '#5A4648'),
         ('#A0522C', '#D88848'), ('#B8B0A8', '#E8E0D4')]


def look(skin, hair, shirt):
    s, S = SKINS[skin]
    h, H = HAIRS[hair]
    return {'s': s, 'S': S, 'h': h, 'H': H, 'c': shirt, 'C': mix(shirt, '#1A1020', .3), 'e': '#1E120E',
            'M': mix(s, '#6A2020', .35)}


def person(im, x, y, size, lk, turn=False, dx=0, hands=None):
    """A seated listener seen from behind, the head's top left at (x, y): turn looks back over the left shoulder;
    dx sways the head; hands: 'clap' (beside the head) or 'apart' (elbows out)."""
    head = (HEAD_TURN if turn else HEAD_BACK)[size]
    body = BODY_BACK[size]
    im = spr(im, body, lk, x, y + len(head))
    im = spr(im, head, lk, x + dx, y)
    if hands:
        w = len(body[0])
        hy = y + len(head) - 1
        if hands == 'clap':
            put(im, x + dx + w // 2, y - 1, lk['s'])
            put(im, x + dx + w // 2 - 1, y, lk['c'])
            put(im, x + dx + w // 2 + 1, y, lk['c'])
        else:
            put(im, x - 1, hy, lk['s'])
            put(im, x + w, hy, lk['s'])
    return im


def blanket(im, x0, x1, y0, y1, c, stripe):
    """A picnic blanket on the slope, in plain colour with a band near each end."""
    for y in range(y0, y1 + 1):
        sh = (y - y0) // 2
        for x in range(x0 - sh, x1 - sh + 1):
            cc = stripe if (x - x0 + sh) in (1, x1 - x0 - 1) else c
            put(im, x, y, mix(cc, '#2A2020', .18 * (y == y1)))
    return im


def shadow(im, x0, x1, y, length):
    """A long soft shadow on the grass, thrown left by the low sun: darkest at the figure, fading at its end."""
    for x in range(x0 - length, x1):
        u = (x1 - x) / max(1, x1 - x0 + length)
        a = .55 * min(1.0, 1.6 * (1 - u))
        put(im, x, y, '#46622E', a)
        if u < .75:
            put(im, x, y - 1, '#46622E', a * .5)
    return im


# (x, y, size, skin, hair, shirt, role): role None, 'turn' (looks round at the sheep), 'clap', 'sway'
CROWD = {
    False: [
        (8, 43, 'S', 3, 1, '#D8603C', 'sway'), (13, 44, 'S', 1, 0, '#3E7CC0', None),
        (46, 44, 'S', 0, 2, '#E8C040', 'sway'),
        (21, 53, 'M', 4, 3, '#E8DCC0', 'turn'), (29, 54, 'M', 0, 4, '#8A4E9A', None),
        (37, 53, 'M', 3, 0, '#C84850', 'clap'), (45, 53, 'M', 2, 1, '#48A060', 'clap'),
        (15, 56, 'L', 2, 0, '#3A6EA8', 'turn'), (25, 57, 'L', 0, 5, '#E07A9A', 'sway'),
        (35, 57, 'L', 1, 3, '#E8E0C8', 'turn'),
    ],
    True: [
        (2, 47, 'S', 3, 1, '#D8603C', 'sway'), (57, 47, 'S', 0, 2, '#E8C040', 'sway'),
        (17, 50, 'M', 4, 3, '#E8DCC0', 'turn'), (25, 50, 'M', 0, 4, '#8A4E9A', None),
        (35, 50, 'M', 3, 0, '#C84850', 'clap'), (43, 50, 'M', 2, 1, '#48A060', 'clap'),
        (16, 56, 'L', 2, 0, '#3A6EA8', 'turn'), (27, 57, 'L', 0, 5, '#E07A9A', 'sway'),
        (38, 56, 'L', 1, 3, '#E8E0C8', 'turn'),
    ],
}
BLANKETS = {
    False: [(6, 18, 47, 48, '#7AA0C8', '#F2E2C0'), (20, 34, 58, 59, '#C8443A', '#F2E2C0'),
            (36, 51, 58, 59, '#4A8AB8', '#F2E2C0'),
            (13, 23, 62, 63, '#3E6EA8', '#E8C850'), (33, 44, 62, 63, '#E0A838', '#B8482E')],
    True: [(16, 32, 54, 55, '#C8443A', '#F2E2C0'), (34, 50, 54, 55, '#4A8AB8', '#F2E2C0'),
           (14, 25, 62, 63, '#3E6EA8', '#E8C850'),
           (36, 47, 61, 63, '#E0A838', '#B8482E')],
}
SHEEP_AT = {False: (1, 51), True: (0, 53)}
FAMILY_AT = {False: (55, 52), True: (55, 50)}


def crowd(im, t, art):
    s = rest(t)
    for x0, x1, y0, y1, c, st in BLANKETS[art]:
        im = blanket(im, x0, x1, y0, y1, c, st)
    turners = [i for i, c in enumerate(CROWD[art]) if c[6] == 'turn']
    for i, (x, y, size, sk_, hr, shirt, role) in enumerate(CROWD[art]):
        lk = look(sk_, hr, shirt)
        h = len(HEAD_BACK[size]) + len(BODY_BACK[size])
        w = len(BODY_BACK[size][1])
        im = shadow(im, x, x + w, y + h - 1, {'S': 6, 'M': 9, 'L': 12}[size])
        turn = role == 'turn' and looking_round(t, turners.index(i))
        dx = (1 if (s + i) % 4 in (1, 2) else 0) if role == 'sway' else 0
        hands = None
        if role == 'clap' and not solo(t):
            hands = 'clap' if (s + i) % 2 == 0 else 'apart'
        im = person(im, x, y, size, lk, turn=turn, dx=dx, hands=hands)
    return im


def solo(t):
    """The harmonica solo, on the singer's clock."""
    return singer_pose(t)[0] == 'harp'


def looking_round(t, order):
    """Three listeners turn round to look at the bleating sheep, one after another, and back after the solo."""
    return 15 + order <= t < 22 + order


# The parent and the child on the shoulders, from behind: the child waves both arms.
PARENT = {'h': '#3A2418', 'H': '#7A5034', 's': '#C08060', 'S': '#8E5A40', 'c': '#5A8A4A', 'C': '#3E6434',
          'j': '#384A6E', 'J': '#283452'}
CHILD = {'h': '#C88E4A', 'H': '#F0C27A', 's': '#E8B08A', 'S': '#B88060', 'c': '#F2C030', 'C': '#C09020',
         'l': '#3A6AB0', 'k': '#E05A4A'}
PARENT_ROWS = ['.hhhh.',
               'hhhhhH',
               'shhhhs',
               '.cccc.',
               'cccccC',
               'cccccC',
               'cccccC',
               'cccccC',
               'jjjjjJ',
               'jj..jJ',
               'jj..jJ']
CHILD_ROWS = ['.hhh.',
              'hhhhH',
              'shhhs',
              'ccccc',
              'ccccC']
ARMS = {'wide': [(-1, 3), (-2, 2), (-2, 1), (-3, 0), (5, 3), (6, 2), (6, 1), (7, 0)],
        'high': [(-1, 3), (-1, 2), (-1, 1), (-2, 0), (5, 3), (5, 2), (5, 1), (6, 0)]}


def family(im, t, art):
    x, y = FAMILY_AT[art]
    s = rest(t)
    im = shadow(im, x, x + 6, 63, 9)
    im = spr(im, PARENT_ROWS, PARENT, x, y)
    cx, cy = x + 1 - 1 + 1, y - 7 + 1
    pose = 'wide' if s % 2 == 0 else 'high'
    for i, (dx, dy) in enumerate(ARMS[pose]):
        put(im, cx - 1 + dx + 1, cy + dy, CHILD['c'] if dy == 3 else CHILD['s'])
    im = spr(im, CHILD_ROWS, CHILD, cx, cy)
    # the child's legs over the parent's shoulders, the parent's hands at the ankles
    for px, py, c in ((cx - 1, cy + 5, 'l'), (cx - 1, cy + 6, 'l'), (cx + 5, cy + 5, 'l'), (cx + 5, cy + 6, 'l'),
                      (cx - 1, cy + 7, 's'), (cx + 5, cy + 7, 's')):
        put(im, px, py, CHILD[c] if c != 's' else PARENT['s'])
    return im


# ---- the sheep at the back of the crowd: a wanderer from the next field

SHEEP = {'o': '#F6F0DE', 'O': '#D6CAAE', 'q': '#ACA088', 'K': '#2E2624', 'k': '#4C403A', 'e': '#E6D8B0',
         'm': '#C05A5A', 'n': '#1A1414'}
SHEEP_BODY = ['..oooo.oo...',
              '.oooooooooo.',
              'oOoooooooooO',
              'oooooooooooO',
              'OoooooooooOO',
              '.qOOOOOOOOq.',
              '..K.K..K.K..',
              '..K.K..K.K..']
SHEEP_HEAD = {
    'listen': (9, -3, ['.k...',
                       'KKKK.',
                       'KeKKK',
                       '.KKKK',
                       '..Kk.']),
    'bleat': (9, -4, ['.k...',
                      'KKKK.',
                      'KeKKK',
                      '.KKKK',
                      '..Kmm',
                      '...KK']),
    'graze': (10, 1, ['.k..',
                      'KKK.',
                      'KeKK',
                      '.KKK',
                      '.KKK',
                      '..Kk']),
}


def sheep_pose(t):
    if 14 <= t < 20:
        return 'bleat'
    if 20 <= t < 28:
        return 'graze'
    return 'listen'


def sheep(im, t, art):
    x, y = SHEEP_AT[art]
    im = shadow(im, x + 1, x + 12, y + 7, 5)
    hx_, hy, rows = SHEEP_HEAD[sheep_pose(t)]
    im = spr(im, SHEEP_BODY, SHEEP, x, y)
    im = spr(im, rows, SHEEP, x + hx_, y + hy + 2)
    return im


def frame(k, art):
    t = tau(k)
    im = sky(art)
    im = clouds(im, art)
    im = sun(im, art)
    im = hills(im, art)
    im = far_trees(im, art)
    im = meadow(im, art)
    im = camp(im, art)
    im = oak(im, art)
    im = stage(im, art)
    im = bunting(im, t, art)
    im = singer(im, t, art)
    im = sheep(im, t, art)
    im = crowd(im, t, art)
    im = family(im, t, art)
    return {(x, y): hx(im[y, x]) for y in range(N) for x in range(N)}


CLIPPED = set()                     # face pixels that drew something into the still sky: there should be none


def face_frame(k):
    out = frame(k, False)
    base = frame(0, False) if k else out
    for y in range(28):
        for x in range(10, 55):
            if out[(x, y)] != base[(x, y)]:
                CLIPPED.add((k, x, y))
    return out


KEEP = {INK} | {stops_colour(SKY, y).upper() for y in range(28)}


@functools.lru_cache(maxsize=None)
def prepare():
    return sk.settle({False: [face_frame(k) for k in range(FRAMES)],
                      True: [frame(k, True) for k in range(FRAMES)]}, KEEP)


def paint(v):
    sk.press(v, prepare()[v.art])


# frame 0 (strumming, head back, the child waving), singing to the mic, bending to the harmonica, the sheep
# bleats and the first head turns, all three turned, the sheep grazes as if nothing happened, singing again,
# head back once more
MOMENTS = (0, 12, 19, 22, 27, 31, 37, 43)

if __name__ == '__main__':
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT, keep=KEEP,
                                 background={"gradient": [SKY[0][1], SKY[2][1]]}, skies={'the afternoon sky': SKY})
    print('face pixels changed beside the clock:', len(CLIPPED) or 'none')
    if CLIPPED:
        problems = problems + [f'{len(CLIPPED)} face pixels change in the still sky, e.g. {min(CLIPPED)}']
    for version in ('face', 'art'):
        sk.key_frames(SLUG, MOMENTS, version)
        sk.every_frame(SLUG, version)
    sk.panel_view(SLUG, MOMENTS)
    sk.finish(problems, code)
