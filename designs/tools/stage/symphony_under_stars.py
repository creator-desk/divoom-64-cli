"""symphony-under-stars: Symphony under the Stars, the third of Music III: Summer Festival. A summer concert in a
park on a deep-blue night with many quiet stars. Across the lawn stands a band shell of our own: a great half-dome
of white ribs, each a step deeper and smaller than the one before, glowing warm from inside, with a shaded side
and a lit inner edge. In the opening sits an orchestra in neat rows, small and known by its instruments: violins
at the front on the left, their bows slanting together, cellos and a double bass on the right, a horn and a
trombone behind on a riser, two copper timpani at the back. On a little podium at the front stands the conductor, seen from behind
in a black coat, baton up. Black park trees stand at the sides, and the lawn before the shell is covered with
picnic blankets in soft colours, people sitting and lying on them, a hamper, a bottle and a few paper cups. Near
us on the left a small child on a rose blanket holds a breadstick.

The story, once a loop: frame 0 shows the baton high and the shell at its brightest. The music swells: the bows
move together in slow, even sweeps, the conductor's arms rise and fall, and a highlight runs along the baton each
time it lifts. The picnickers sway a little. At the climax the timpani roll, the conductor flings both arms high
and the shell's light swells a step. Then a soft passage: the light eases, and fireflies rise from the lawn, each a
soft glow that brightens and fades over many frames. The child, who watched the big gesture, lifts the breadstick
and copies it. The baton lifts again to where the loop began.

How it keeps calm: everything steps on the shared beat of three frames (two that may change, one that holds),
the light and the fireflies included; fireflies glide by fractions of a pixel and swell and fade slowly, so none
blinks. The face keeps the still starry sky behind the clock: the shell and the lawn lie below row 28, and
fireflies rise above it only in the side columns. The art version raises a larger shell into the sky, with a
harp, a flute, a clarinet and trumpets on a second riser, and lets the fireflies rise among the stars."""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import N, INK, rgb, hexc, mix, stops_colour  # noqa: E402

SLUG = 'symphony-under-stars'
FRAMES = 48
SPEED = 200
STEPS = 32                          # the beat's distinct moments in a loop
META = {"title": "Symphony under the Stars", "category": "creative",
        "description": "An orchestra plays in a glowing park band shell on a summer night, picnic blankets on the "
                       "lawn and fireflies rising. #music #orchestra #pixelart"}

# A deep-blue summer night, top to bottom as (row, colour): the darkest behind the clock, a little lighter at the
# tree line.
SKY = [(0, '#050A22'), (10, '#08102E'), (20, '#0C173A'), (28, '#112048'), (36, '#172A56'), (46, '#1C3260')]
ART_SKY = [(0, '#050A22'), (12, '#091230'), (24, '#0F1C42'), (34, '#152752'), (46, '#1C3260')]

# The story, on the 32 moments of a loop.
CLIMAX = (12, 13, 16)               # the timpani roll and the big gesture: from, full, to
SOFT = (17, 27)                     # the soft passage: the light eased, fireflies rising
COPY = (21, 26)                     # the child copies the big gesture


def tau(k):
    """The shared beat: two frames that may change, then one that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def col(h):
    return np.array(rgb(h), float) / 255.0


def hx(c):
    return hexc(np.clip(c, 0, 1) * 255)


YY, XX = np.mgrid[0:N, 0:N].astype(float)
CX, CY = XX + .5, YY + .5


def over(im, mask, c, a=1.0):
    """Paint colour c where mask is set, at opacity a (a number or an array)."""
    m = (mask.astype(float) * a)[..., None]
    return im * (1 - m) + np.asarray(c) * m


def screen(im, c, a):
    a = np.clip(a, 0, 1)[..., None] if isinstance(a, np.ndarray) else a
    return 1 - (1 - im) * (1 - c * a)


def disc(x, y, r, squash=1.0):
    return np.hypot(CX - x, (CY - y) * squash) <= r


def seg(x0, y0, x1, y1, w):
    vx, vy = x1 - x0, y1 - y0
    u = np.clip(((CX - x0) * vx + (CY - y0) * vy) / max(1e-6, vx * vx + vy * vy), 0, 1)
    return np.hypot(CX - x0 - u * vx, CY - y0 - u * vy) <= w / 2


def poly(points):
    inside = np.zeros((N, N), bool)
    for (xa, ya), (xb, yb) in zip(points, points[1:] + points[:1]):
        cross = ((ya > CY) != (yb > CY))
        xs = xa + (CY - ya) * (xb - xa) / np.where(yb == ya, 1e-6, yb - ya)
        inside ^= cross & (CX < xs)
    return inside


def tops(m):
    up = np.zeros_like(m)
    up[1:] = m[:-1]
    return m & ~up


def edge(m, dx, dy):
    """The pixels of a mask with nothing of it at (dx, dy) from them."""
    nb = np.zeros_like(m)
    ys, xs = slice(max(0, -dy), N - max(0, dy)), slice(max(0, -dx), N - max(0, dx))
    yd, xd = slice(max(0, dy), N - max(0, -dy)), slice(max(0, dx), N - max(0, -dx))
    nb[ys, xs] = m[yd, xd]
    return m & ~nb


def put(im, x, y, c, a=1.0):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + np.asarray(c) * a


def cyc(t, points):
    """A value that runs through (step, value) points and back to the first at STEPS, eased between."""
    pts = list(points) + [(points[0][0] + STEPS, points[0][1])]
    t = t % STEPS
    if t < pts[0][0]:
        t += STEPS
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if a <= t <= b:
            return va + (vb - va) * sk.ease((t - a) / max(1e-6, b - a))
    return pts[0][1]


# ---- the light of the shell: brightest at frame 0, a dip as the music builds, a step up at the climax, eased in
# the soft passage, and back up as the baton lifts again

def level(t):
    return cyc(t, [(0, 1.0), (3, 1.0), (8, .8), (11, .84), (13, 1.0), (16, 1.0), (19, .66), (26, .62), (29, .8)])


def soft(t):
    """How far into the soft passage the music is, 0..1."""
    return cyc(t, [(0, 0.0), (16, 0.0), (19, 1.0), (26, 1.0), (30, 0.0)])


# ---- the sky, stars and trees

def stars(art):
    """Many quiet stars: (x, y, brightness). Under the clock and date they stay dim, so the text keeps its contrast."""
    rng = np.random.RandomState(21)
    out = []
    for _ in range(140):
        x, y = rng.randint(0, N), rng.randint(0, 40 if art else 34)
        b = .2 + .7 * rng.rand() ** 2.6
        if not art and 15 <= x <= 47 and 2 <= y <= 26:
            b = min(b, .12)
        out.append((x, y, b))
    return out


def sky(art):
    stops = ART_SKY if art else SKY
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = col(stops_colour(stops, y))
    for x, y, b in stars(art):
        c = col('#FFF2D8') if b > .7 else col('#C8D4FF')
        im[y, x] = im[y, x] * (1 - b) + c * b
    return im


def far_trees(im, top_at):
    """A soft line of far trees behind the shell, dark blue-green."""
    for x in range(N):
        h = top_at + 2.2 * math.sin(x * .41 + 1) + 1.3 * math.sin(x * 1.13) + .8 * math.sin(x * 2.7 + 2)
        for y in range(int(math.ceil(h)), N):
            im[y, x] = col('#0A1824')
        im[int(math.ceil(h)), x] = col('#14283A')
    return im


def tree(im, cx, top, bottom, width, lean, light_side, art, clip=None):
    """A park tree in silhouette: a broad crown of soft lobes over a short trunk, two dark tones, a cool rim of
    starlight on top and a faint warm rim on the side facing the shell."""
    rng = np.random.RandomState(int(cx * 7 + top))
    crown = np.zeros((N, N), bool)
    h = bottom - top
    lobes = []
    for i in range(9):
        u = i / 8
        ly = top + 3 + (h * .62) * u + rng.rand() * 2
        lx = cx + lean * u * 4 + (rng.rand() - .5) * width * (.55 + .45 * math.sin(math.pi * min(1, u * 1.2)))
        r = width * (.28 + .2 * math.sin(math.pi * min(1, u * 1.1 + .1))) + rng.rand() * 1.5
        lobes.append((lx, ly, r))
        crown |= disc(lx, ly, r, 1.05)
    trunk = seg(cx + lean * 2.5, top + h * .7, cx + lean * 3, bottom, 2.4 if width > 7 else 1.8)
    if clip is not None:
        crown &= clip
        trunk &= clip
    im = over(im, trunk, col('#060B10'))
    im = over(im, crown, col('#081414'))
    inner = np.zeros((N, N), bool)
    for lx, ly, r in lobes:
        inner |= disc(lx + .8 * light_side, ly + 1.2, r * .78, 1.05)
    im = over(im, crown & inner, col('#0C1C1C'))
    rimc = tops(crown) | (edge(crown, 0, -1) & edge(crown, -light_side, 0))
    im = over(im, rimc & crown, col('#1E3448'), .8)
    warm = edge(crown, light_side, 0) & (CY > top + h * .3)
    im = over(im, warm, col('#4A3A2E'), .55)
    return im


# ---- the band shell

GEOM = {  # centre, the stage's floor row, outer radii, ribs, a rib's depth in rows at the crown and in columns at the
          # feet, the inner centre's shift a rib (seen a little from the left), the players' head row
    False: dict(cx=31.5, yb=48.0, ax=24.5, ay=19.4, ribs=3, th=(2.7, 2.2, 1.8), tw=(3.0, 2.4, 2.0), off=1.0),
    True: dict(cx=31.5, yb=47.0, ax=30.5, ay=32.4, ribs=4, th=(3.6, 3.0, 2.6, 2.2), tw=(3.6, 3.0, 2.6, 2.2), off=1.0),
}


def rib_radius(g, i):
    """Rib i's front ellipse: centre x, radius across, radius up. Each rib lies a step deeper and smaller; seen a
    little from the left, its centre moves right, so the left side of every step shows more of its depth."""
    return g['cx'] + g['off'] * i, g['ax'] - sum(g['tw'][:i]), g['ay'] - sum(g['th'][:i])


def rib_r(g, i):
    cx, ax, ay = rib_radius(g, i)
    return np.hypot((CX - cx) / ax, np.minimum(0, CY - g['yb']) / ay)


def within(g, i):
    return (rib_r(g, i) <= 1) & (CY <= g['yb'] + .5)


def ring(m):
    """The pixels of a mask that touch something outside it (4-neighbours)."""
    inner = np.ones((N, N), bool)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        inner &= np.roll(np.roll(m, dy, 0), dx, 1)
    return m & ~inner


SHADOW, MID, BRIGHT = col('#5E5878'), col('#D8C6AE'), col('#FFF2D4')


def shell(im, t, art):
    g = GEOM[art]
    L = level(t)
    yb = g['yb']
    R = g['ribs']
    # a soft warm glow on the night round the shell (on the face only below row 28)
    cx, ax, ay = rib_radius(g, 0)
    d = (np.hypot((CX - cx) / ax, np.minimum(0, CY - yb) / ay) - 1) * min(ax, ay)
    halo = np.clip(1 - d / 5.0, 0, 1) ** 2 * (.1 + .12 * L) * (CY <= yb + 1)
    if not art:
        halo = halo * np.clip(CY - 28, 0, 1)
    im = screen(im, col('#FFB878'), halo)
    # the back wall: lit warm to the players' heads, fading above to a dusky rose and blue
    inside = within(g, R)
    cxi, axi, ayi = rib_radius(g, R)
    u = np.clip((yb - CY) / ayi, 0, 1)                  # 0 at the floor, 1 at the inner crown
    head = .52 if art else .62
    a = np.clip(u / head, 0, 1)[..., None]
    b = np.clip((u - head) / (1 - head), 0, 1)[..., None]
    warm = col('#FFE6A8') * (1 - a) + col('#F4B47A') * a
    cool = col('#E8A486') * (1 - b) + col('#7A5E8C') * b
    wall = np.where((u <= head)[..., None], warm, cool)
    wall = wall * (.6 + .4 * L) * (1 - .12 * (np.abs(CX - cxi) / axi) ** 2)[..., None]
    im = np.where(inside[..., None], wall, im)
    # the ribs, outer first. The band between a rib's lip and the next rib in is the inside of that rib: shaded
    # where it curves away at the top and on the right, lit warm from the stage near the floor and towards its
    # inner edge. Each rib's front lip is a pale line.
    for i in range(R):
        cx, ax, ay = rib_radius(g, i)
        band = within(g, i) & ~within(g, i + 1)
        ro, ri = rib_r(g, i), rib_r(g, i + 1)
        f = np.clip((1 - ro) / np.maximum(1e-6, (1 - ro) + (ri - 1)), 0, 1)     # 0 at the lip, 1 at the inner edge
        ang = np.arctan2(np.maximum(0, yb - CY) / ay, (CX - cx) / ax)
        side = np.cos(ang)                                                    # 1 at the right, -1 at the left
        low = np.clip((CY - (yb - ay * .55)) / (ay * .55), 0, 1)              # 1 near the floor
        v = (.16 + .62 * f ** .8 + .16 * low + .06 * i / max(1, R - 1)) * (1 - .5 * np.clip(side, 0, 1) ** 1.0)
        v = v * (1 - .12 * np.clip(-side - .4, 0, 1))
        v = np.clip(v * (.8 + .2 * L), 0, 1)[..., None]
        c = np.where(v < .5, SHADOW * (1 - v / .5) + MID * (v / .5), MID * (1 - (v - .5) / .5) + BRIGHT * ((v - .5) / .5))
        c = c + col('#FFB060') * (.12 * low * L)[..., None]
        im = np.where(band[..., None], c, im)
        if i == 0:
            # the outer lip: cool starlight on the crown, warm lower down
            lip = ring(within(g, i)) & band
            topw = np.clip((yb - CY) / ay, 0, 1)[..., None]
            im = over(im, lip, (col('#B8C2E0') * topw + BRIGHT * (1 - topw)) * (.72 + .1 * L))
    # the shell's back edge against the night, seen past its right side
    cx, ax, ay = rib_radius(g, 0)
    r0 = np.hypot((CX - cx + 1.2) / (ax + 1.2), np.minimum(0, CY - yb) / (ay + .7))
    back = (r0 <= 1) & ~within(g, 0) & (CY <= yb + .5) & (CX > cx - ax * .6)
    im = over(im, back, col('#30304C'))
    # the stage: a lit floor inside, a front edge and a dark skirt
    floor = (CY > yb - 1) & (CY <= yb + 1) & (np.abs(CX - g['cx'] - .5) <= ax + .5)
    im = over(im, floor & (CY <= yb), col('#B88458') * (.7 + .3 * L))
    im = over(im, floor & (CY > yb), col('#F0D29A') * (.7 + .3 * L))
    skirt = (CY > yb + 1) & (CY <= yb + 3) & (np.abs(CX - g['cx'] - .5) <= ax + .5)
    im = over(im, skirt, col('#16182A'))
    im = over(im, skirt & (CY <= yb + 2), col('#2A2A40'))
    return im


# ---- the orchestra: small players known by their instruments

SKIN = ['#F0BC96', '#C88A60', '#8C5434', '#E0A47A', '#5E3422', '#D49A70', '#A86A44']
HAIR = ['#2A1C18', '#5A3420', '#141014', '#8A8484', '#B07A3A', '#3A2418', '#D8D0C4']
SUIT = col('#141220')
SUIT_LIT = col('#2E2A40')


SPRITES = {  # facing us, the top of the head at the top left's second column
    'violin': ['.HH..', '.FF..', 'kkkVv', 'KKKvV', 'KKK..', '.L.L.'],
    'cello': ['.HH..', '.FF..', 'kkWkk', 'KVVvK', '.VVv.', '.VVv.', '..v..'],
    'bass': ['.HH...', '.FF.v.', 'kWkkV.', 'KKKVVv', 'KKKVVv', '.L.VVv', '.L..v.'],
    'trumpet': ['.HH...g', '.FFGGGY', 'kWkk..g', 'KKKK...', 'KKKK...'],
    'horn': ['.HH..', '.FF..', 'kWkk.', 'YGGKK', 'gGGKK'],
    'trombone': ['.HH.', '.FF.', 'kGkk', 'KGKK', 'KGKK', '.Y..'],
    'flute': ['.HH....', '.FFSSSS', 'kWkk...', 'KKKK...', 'KKKK...'],
    'clarinet': ['.HH.', '.FF.', 'kDkk', 'KDKK', 'KSKK'],
    'plain': ['.HH.', '.FF.', 'kWkk', 'KKKK', 'KKKK'],
}
WOOD = {'V': '#C06A2C', 'v': '#7A3A1A', 'G': '#F0B838', 'g': '#B07820', 'Y': '#FFEC9A', 'S': '#E8ECF4',
        'D': '#2A2028', 'W': '#F0E8DC', 'K': '#15131F', 'k': '#3A3448', 'L': '#0E0C16'}


def player(im, x, y, i, L, kind, bow=1):
    """A seated player facing us, the top of the head at (x, y); bow: 0, 1, 2, the bow's place in its stroke."""
    lit = .8 + .2 * L
    skin, hair = col(SKIN[i % len(SKIN)]), col(HAIR[(i * 3 + 1) % len(HAIR)])
    rows = SPRITES[kind]
    cells = {(x - 1 + q, y + j) for j, row in enumerate(rows) for q, ch in enumerate(row) if ch != '.'}
    heads = {(x - 1 + q, y + j) for j, row in enumerate(rows[:2]) for q, ch in enumerate(row) if ch in 'HF'}
    for px, py in heads:            # a soft dark edge round the head, so a face shows on the warm wall
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (-1, -1), (1, -1)):
            if (px + dx, py + dy) not in cells:
                put(im, px + dx, py + dy, col('#3A2228'), .6)
    for j, row in enumerate(rows):
        for q, ch in enumerate(row):
            if ch == '.':
                continue
            if ch == 'H':
                c = hair * (1.15 if j == 0 else 1)
            elif ch == 'F':
                c = skin * lit * (1.0 if q == 1 else .88)
            else:
                c = col(WOOD[ch]) * (lit if ch not in 'KLk' else 1)
            put(im, x - 1 + q, y + j, c)
    pale = col('#F6ECD4') * lit
    if kind == 'violin':        # the bow, dark on the wall, rises from the strings and slides along its length
        a = (-1.0, 0.0, 1.0)[bow]
        for s in range(4):
            u = a + s
            if u >= 0:
                put(im, x + 3.4 + .75 * u, y + 2.2 - u, col('#3A261C'))
            else:
                put(im, x + 3.4 + .75 * u, y + 2.2 - u, pale)
    elif kind == 'cello':
        for s in range(4):
            put(im, x - 3 + bow + s, y + 4, pale)
    elif kind == 'bass':
        for s in range(3):
            put(im, x + 1 + bow + s, y + 4, pale)
    return im


def timpani(im, x, y, L, t, roll):
    """Two copper kettles with pale heads and their player behind, the mallets taking turns on the roll."""
    lit = .8 + .2 * L
    im = player(im, x + 5, y - 4, 1, L, 'plain')
    for kx, w in ((x, 5), (x + 6, 4)):
        for q in range(w):
            put(im, kx + q, y, col('#F4E8D0') * lit * (1.08 if roll else 1))
            put(im, kx + q, y + 1, (col('#E08840') if q < w - 1 else col('#9A4C22')) * lit)
            if 0 < q < w - 1:
                put(im, kx + q, y + 2, col('#A85428') * lit)
    up_l = roll and t % 2 == 0
    up_r = roll and t % 2 == 1
    for mx, up in ((x + 3, up_l), (x + 7, up_r)):
        put(im, mx, y - (2 if up else 1), col('#F4ECDC') * lit)
        put(im, mx, y - (1 if up else 0), col('#8A7060') * lit)
    return im


def harp(im, x, y, L):
    """A concert harp: a gold pillar, a curved neck, a sound board slanting down to the foot, pale strings."""
    lit = .8 + .2 * L
    for j in range(11):
        put(im, x, y + j, col('#F0C048') * lit)
    for q, dy in ((1, -1), (2, -1), (3, 0), (4, 0), (5, 1)):
        put(im, x + q, y + dy, col('#F0C048') * lit)
    for j in range(1, 11):
        q = 5 - (j - 1) * 4 // 9
        put(im, x + q, y + j, col('#B07028') * lit)
        for s in range(1, q):
            put(im, x + s, y + j, col('#FFF0C8') * lit, .28)
    return im


def bow_at(t):
    """The bows' place in their stroke: three slow, even sweeps while the music swells, a slow one in the soft
    passage, at rest between."""
    if 2 <= t < 14:
        return (1, 2, 2, 1, 0, 0)[(t - 2) % 6]
    if 18 <= t < 26:
        return (1, 1, 2, 2, 1, 1, 0, 0)[(t - 18) % 8]
    return 1


LAYOUT = {  # risers (top row, x from, x to), timpani, harp, rows of players (head row, [(x, instrument)]), back first;
            # the middle stays clear behind the conductor
    False: dict(risers=[(41, 19, 50)], timpani=(39, 39),
                rows=[(36, [(22, 'horn'), (26, 'trombone')]),
                      (41, [(17, 'violin'), (23, 'violin'), (39, 'cello'), (44, 'cello'), (48, 'bass')])]),
    True: dict(risers=[(33, 19, 52), (39, 16, 55)], timpani=(40, 32), harp=(16, 26),
               rows=[(28, [(23, 'horn'), (27, 'trombone')]),
                     (34, [(21, 'flute'), (41, 'clarinet'), (45, 'trumpet'), (50, 'trumpet')]),
                     (40, [(15, 'violin'), (21, 'violin'), (27, 'violin'), (39, 'cello'), (44, 'cello'),
                           (49, 'cello'), (53, 'bass')])]),
}


def orchestra(im, t, art):
    L = level(t)
    roll = CLIMAX[0] <= t <= CLIMAX[2]
    b = bow_at(t)
    lay = LAYOUT[art]
    inside = within(GEOM[art], GEOM[art]['ribs'])
    for y0, x0, x1 in lay['risers']:
        m = (CY > y0) & (CY <= y0 + 2) & (CX > x0) & (CX <= x1 + 1) & inside
        im = over(im, m, col('#8A5E3C') * (.7 + .3 * L))
        im = over(im, m & (CY <= y0 + 1), col('#E0BC88') * (.7 + .3 * L))
    im = timpani(im, *lay['timpani'], L, t, roll)
    if 'harp' in lay:
        im = harp(im, *lay['harp'], L)
    n = 0
    for y, players in lay['rows']:
        for x, kind in players:
            im = player(im, x, y, n, L, kind, b)
            n += 1
    return im


# ---- the conductor, from behind, on a little podium at the front of the stage

POSES = {  # (left hand, right hand, baton tip) from the shoulders' middle; the right hand holds the baton
    'high': ((-4.6, -4.2), (4.6, -5.0), (6.2, -9.0)),
    'mid': ((-5.6, -1.2), (5.6, -2.0), (8.4, -4.6)),
    'low': ((-4.8, 1.6), (5.0, 1.0), (8.6, -.6)),
    'wide': ((-6.6, -5.6), (6.4, -6.4), (7.8, -10.4)),
    'cut': ((-7.0, -1.6), (7.2, -2.2), (10.8, -3.2)),
    'soft': ((-3.8, 2.0), (4.4, 1.4), (7.4, -1.2)),
    'soft2': ((-4.4, 1.0), (4.8, .4), (7.8, -2.4)),
}
RANK = {'low': 0, 'soft': 0, 'soft2': 1, 'cut': 1, 'mid': 1, 'high': 2, 'wide': 3}
TIMELINE = [(0, 'high'), (3, 'mid'), (5, 'low'), (7, 'mid'), (9, 'high'), (11, 'mid'), (12, 'wide'), (15, 'cut'),
            (17, 'soft'), (20, 'soft2'), (23, 'soft'), (26, 'soft2'), (28, 'mid'), (30, 'high'), (STEPS, None)]
MAESTRO = {False: (32.0, 39.4, 1.0), True: (32.0, 36.0, 1.2)}    # the shoulders' middle and the size


def pose(t):
    return sk.pose_at(TIMELINE, t % STEPS)


def conductor(im, t, art):
    g = GEOM[art]
    L = level(t)
    sx, sy, s = MAESTRO[art]
    name, into, _ = pose(t)
    # the podium
    pod = (np.abs(CX - sx) <= 4.5) & (CY > g['yb'] - 1) & (CY <= g['yb'] + 3)
    im = over(im, pod, col('#2E1C14'))
    im = over(im, pod & (CY <= g['yb']), col('#8A5A34') * (.7 + .3 * L))
    foot = g['yb'] - .4
    legs = seg(sx - 1.1 * s, sy + 5 * s, sx - 1.2 * s, foot, 1.7 * s) | seg(sx + 1.1 * s, sy + 5 * s, sx + 1.2 * s, foot, 1.7 * s)
    coat = poly([(sx - 3.3 * s, sy + .7), (sx - 1.5 * s, sy - .5), (sx + 1.5 * s, sy - .5), (sx + 3.3 * s, sy + .7), (sx + 2.8 * s, sy + 5.6 * s), (sx + 1.4 * s, sy + 6.6 * s),
                 (sx, sy + 5.4 * s), (sx - 1.4 * s, sy + 6.6 * s), (sx - 2.8 * s, sy + 5.6 * s)])
    head = disc(sx, sy - 2.8 * s, 1.85 * s)
    neck = seg(sx, sy - 1.2 * s, sx, sy, 1.6 * s)
    lh, rh, tip = POSES[name]
    hl = (sx + lh[0] * s, sy + lh[1] * s)
    hr = (sx + rh[0] * s, sy + rh[1] * s)
    tp = (sx + tip[0] * s, sy + tip[1] * s)
    sl, sr = (sx - 2.6 * s, sy + .4), (sx + 2.6 * s, sy + .4)

    def arm(sh, hand):
        el = (sh[0] + (hand[0] - sh[0]) * .5 + (1.0 if hand[0] > sh[0] else -1.0) * .6, sh[1] + (hand[1] - sh[1]) * .5 + .6)
        return seg(*sh, *el, 1.8 * s) | seg(*el, *hand, 1.6 * s), el
    al, el_l = arm(sl, hl)
    ar, el_r = arm(sr, hr)
    cuffs = disc(sl[0] + (hl[0] - sl[0]) * .82, sl[1] + (hl[1] - sl[1]) * .82, .7 * s) | \
        disc(sr[0] + (hr[0] - sr[0]) * .82, sr[1] + (hr[1] - sr[1]) * .82, .7 * s)
    body = legs | coat | neck | al | ar
    im = over(im, body, col('#100E18'))
    im = over(im, (tops(body) | edge(body, -1, 0) | edge(body, 1, 0)) & ~legs, col('#3E3648'))
    im = over(im, cuffs & (al | ar), col('#E8E2D8') * (.8 + .2 * L))
    hands = disc(*hl, .75 * s) | disc(*hr, .75 * s)
    im = over(im, hands, col('#E8B490') * (.8 + .2 * L))
    im = over(im, disc(sx - 1.95 * s, sy - 2.5 * s, .55) | disc(sx + 1.95 * s, sy - 2.5 * s, .55), col('#C88A6A') * (.8 + .2 * L))
    im = over(im, head, col('#1E1820'))
    im = over(im, tops(head) | (edge(head, -1, 0) & (CY < sy - 2.9 * s)) | (edge(head, 1, 0) & (CY < sy - 2.9 * s)),
              col('#9A9098') * (.85 + .15 * L))
    # the baton, pale; a highlight runs along it as it lifts
    bat = seg(*hr, *tp, .95) & ~disc(*hr, .6)
    im = over(im, bat, col('#2E2834'))              # dark against the lit shell
    put(im, *tp, col('#E8E2DA') * (.85 + .15 * L))   # its tip catches the light
    prev = pose(t - 1)[0]
    before = pose(t - 2)[0]
    if RANK[name] > RANK[prev]:
        put(im, hr[0] + (tp[0] - hr[0]) * .5, hr[1] + (tp[1] - hr[1]) * .5, col('#FFFFFF'))
    elif into == 1 and RANK[name] > RANK[before]:
        put(im, hr[0] + (tp[0] - hr[0]) * .92, hr[1] + (tp[1] - hr[1]) * .92, col('#FFFFFF'))
    return im


# ---- the lawn and the picnic

def lawn(im, t, art):
    """Dark blue-green grass, lit warm in a broad pool before the stage."""
    g = GEOM[art]
    L = level(t)
    top = g['yb'] + 3
    grass = CY > top
    u = np.clip((CY - top) / (N - top), 0, 1)[..., None]
    base = col('#0C2026') * (1 - u) + col('#10282A') * u
    pool = (np.clip(1 - np.hypot((CX - g['cx']) / 30, (CY - top) / 10), 0, 1) ** 1.3 * (.3 + .3 * L))[..., None]
    c = base * (1 - pool) + col('#5A5A42') * pool
    im = np.where(grass[..., None], c, im)
    rng = np.random.RandomState(5)
    for _ in range(70):                        # tufts, still, a little lighter
        x, y = rng.randint(0, N), rng.randint(int(top) + 1, N)
        im[y, x] = im[y, x] * 1.3 + col('#06140C') * .3
    return im


def warmth(x, y):
    """How much of the shell's light reaches a place on the lawn, 0..1."""
    return float(np.clip(1 - math.hypot((x - 32) / 34, (y - 50) / 16), 0, 1))


BLANKET = {  # soft colours: main, near edge
    'rose': ('#C27A8C', '#F2C2C8'), 'sage': ('#7C9C7E', '#CADCB4'), 'blue': ('#6C86B6', '#C6D6EE'),
    'butter': ('#D6B86C', '#F6E6B2'), 'lilac': ('#9A88BA', '#DED2EE'), 'cream': ('#C6B8A2', '#EEE6D2'),
}


def lit_by(x, y, L):
    return .45 + .45 * warmth(x, y) * (.6 + .4 * L)


def blanket(im, x0, x1, y0, y1, kind, L, check=False):
    """A blanket on the grass in perspective: wider at its near edge, a pale near hem, checks if asked."""
    main, hem = (col(c) for c in BLANKET[kind])
    for y in range(y0, y1 + 1):
        s = (y - y0) * .35
        lit = lit_by((x0 + x1) / 2, y, L)
        for x in range(int(round(x0 - s)), int(round(x1 + s)) + 1):
            c = main
            if check and ((x // 2) + y) % 2:
                c = main * .72 + hem * .28
            if y == y1:
                c = hem * .9
            put(im, x, y, c * lit)
    return im


def sitter(im, x, y, i, L, sway=0, size=1):
    """Someone sitting, from behind, facing the shell: a round head of hair lit on top by the shell, shoulders
    wider than the head in a coloured top. size 1: far (4 rows); size 2: near (8 rows)."""
    hair = col(HAIR[(i * 5 + 2) % len(HAIR)])
    top = col(['#B85E5A', '#5A7EA6', '#CDB88A', '#668E6C', '#9A6E9A', '#D8D6CE', '#C8844E'][i % 7])
    lit = lit_by(x, y, L)
    rim = col('#F0C08A') * (.6 + .4 * L)
    x = x + sway
    top = top * .55 + col('#141A28') * .45
    if size == 1:
        for q in (0, 1):
            put(im, x + q, y, hair * .5 + rim * (.25 + .5 * warmth(x, y)))
            put(im, x + q, y + 1, hair * .6)
        for q in range(-1, 3):
            put(im, x + q, y + 2, top * lit * (1.0 if q in (0, 1) else .85) + rim * (.12 if q in (0, 1) else .05))
            put(im, x + q, y + 3, top * lit * .7)
    else:
        head = disc(x + 1, y + 1.7, 1.75)
        body = disc(x + 1, y + 6.4, 3.2, 1.15) & (CY > y + 3.4) & (CY <= y + 8.5)
        ears = disc(x - .75, y + 2.1, .55) | disc(x + 2.75, y + 2.1, .55)
        skin = col(SKIN[(i * 2) % len(SKIN)])
        im = over(im, body, top * lit)
        im = over(im, tops(body), top * lit * .9 + rim * .3)
        im = over(im, ears, skin * lit * .8)
        im = over(im, head, hair * .7)
        im = over(im, tops(head), hair * .4 + rim * .6)
    return im


def lier(im, x, y, i, L):
    """Someone lying on a blanket propped on an elbow, facing the shell: head at the left, legs to the right."""
    hair = col(HAIR[(i * 5 + 1) % len(HAIR)])
    top = col(['#5A7EA6', '#B85E5A', '#668E6C', '#CDB88A'][i % 4])
    lit = lit_by(x, y, L)
    rim = col('#F0C08A') * (.6 + .4 * L)
    put(im, x, y, hair * lit + rim * .3)
    put(im, x + 1, y, hair * lit + rim * .3)
    put(im, x, y + 1, hair * lit * .8)
    put(im, x + 1, y + 1, top * lit)
    put(im, x - 1, y + 2, top * lit * .8)        # the propped elbow
    for q in range(1, 5):
        put(im, x + q, y + 2, top * lit * (1.0 if q < 4 else .9))
    for q in range(5, 9):
        put(im, x + q, y + 2, col('#3E4C6E') * lit)
    put(im, x + 3, y + 1, top * lit * .85)
    return im


def hamper(im, x, y, L):
    lit = lit_by(x, y, L) * 1.1
    for j in range(3):
        for q in range(5):
            put(im, x + q, y + j, (col('#B08442') if (q + j) % 2 else col('#8A6230')) * lit)
    for q in range(5):
        put(im, x + q, y, col('#D4A464') * lit)
    for p in ((x + 1, y - 1), (x + 3, y - 1), (x + 2, y - 2)):
        put(im, *p, col('#7A5428') * lit)


def bottle(im, x, y, L):
    lit = lit_by(x, y, L) * 1.2
    put(im, x, y - 1, col('#1E4A30') * lit)
    for j in range(3):
        put(im, x, y + j, col('#2C6A44') * lit)
    put(im, x, y + 1, col('#9AD8AE') * lit, .6)


def cup(im, x, y, L):
    lit = lit_by(x, y, L) * 1.25
    put(im, x, y, col('#F6F2EA') * lit)
    put(im, x, y + 1, col('#CEC6BC') * lit)


PICNIC = [  # blankets (x0, x1, y0, y1, colour, checks) and who and what is on them, far first
    ((2, 9, 52, 53, 'sage', False), [('s', 3, 49), ('s', 7, 49)]),
    ((13, 20, 52, 53, 'lilac', False), [('s', 16, 49)]),
    ((43, 50, 52, 53, 'cream', False), [('s', 44, 49), ('cup', 49, 52)]),
    ((54, 62, 52, 53, 'blue', False), [('s', 56, 49), ('s', 59, 49)]),
    ((1, 12, 56, 58, 'lilac', False), [('l', 3, 54), ('cup', 10, 57)]),
    ((22, 33, 55, 57, 'blue', True), [('s', 24, 52), ('s', 29, 52)]),
    ((38, 50, 55, 57, 'sage', False), [('s', 40, 52), ('l', 43, 54), ('bottle', 49, 54)]),
    ((2, 26, 60, 63, 'butter', True), [('S', 6, 53), ('S', 14, 54), ('hamper', 20, 58), ('cup', 11, 61),
                                       ('bottle', 24, 58)]),
]


def sway_at(t, x):
    """A slow sway, a pixel to the side and back, rolling across the lawn while the music swells."""
    if not 2 <= t < 17:
        return 0
    return 1 if math.sin(2 * math.pi * (t / 6 - x / 30)) > .5 else 0


def picnic(im, t, art):
    L = level(t)
    n = 0
    for (x0, x1, y0, y1, kind, check), things in PICNIC:
        im = blanket(im, x0, x1, y0, y1, kind, L, check)
        for what, x, y in things:
            n += 1
            if what == 's':
                im = sitter(im, x, y, n, L, sway_at(t, x))
            elif what == 'S':
                im = sitter(im, x, y, n, L, sway_at(t, x), size=2)
            elif what == 'l':
                im = lier(im, x, y, n, L)
            elif what == 'hamper':
                hamper(im, x, y, L)
            elif what == 'bottle':
                bottle(im, x, y, L)
            elif what == 'cup':
                cup(im, x, y, L)
    return im


# ---- the child with the breadstick, on a rose blanket near us on the left

CHILD = [(0, 'rest'), (COPY[0], 'up'), (COPY[0] + 2, 'wide'), (COPY[0] + 4, 'cut'), (COPY[1], 'rest'), (STEPS, None)]
CHILD_ARM = {  # the hand and the breadstick's far end, from the middle of the head
    'rest': ((4.2, 6.4), (5.4, 1.2)),
    'up': ((4.6, -.8), (6.8, -6.4)),
    'wide': ((3.8, -3.0), (4.6, -9.4)),
    'cut': ((6.2, 2.4), (7.4, 7.8)),
}
CHILD_AT = (55.5, 53.5)


def child(im, t, art):
    L = level(t)
    im = blanket(im, 42, 63, 59, 63, 'rose', L)
    cup(im, 46, 61, L)
    cup(im, 48, 62, L)
    name = sk.pose_at(CHILD, t % STEPS)[0]
    x, y = CHILD_AT
    lit = .62
    hair, shirt, skin = col('#9A6A38'), col('#D85A4A'), col('#E8A882')
    rim = col('#F0C08A') * (.6 + .4 * L)
    body = poly([(x - 3.2, y + 3.0), (x + 3.2, y + 3.0), (x + 3.9, y + 6.0), (x + 4.2, y + 10.5), (x - 4.2, y + 10.5),
                 (x - 3.9, y + 6.0)])
    head = disc(x, y, 2.75)
    ears = disc(x - 2.85, y + .7, .7) | disc(x + 2.85, y + .7, .7)
    (hx_, hy_), (tx, ty) = CHILD_ARM[name]
    sh = (x + 2.6, y + 4.2)
    el = ((sh[0] + x + hx_) / 2 + 1.0, (sh[1] + y + hy_) / 2 + .6)
    arm = seg(*sh, *el, 1.7) | seg(*el, x + hx_, y + hy_, 1.4)
    hand = disc(x + hx_, y + hy_, .8)
    stick = seg(x + hx_, y + hy_, x + tx, y + ty, 1.05)
    im = over(im, stick, col('#D8A860'))
    im = over(im, stick & (tops(stick) | edge(stick, 1, 0)), col('#F8DCA0'))
    im = over(im, body, shirt * lit)
    im = over(im, tops(body), shirt * .9 + rim * .1)
    im = over(im, arm, shirt * lit * .92)
    im = over(im, tops(arm) | edge(arm, 1, 0), shirt * .95)
    im = over(im, ears, skin * lit)
    im = over(im, head, hair)
    crown = tops(head) | (edge(head, 1, 0) & (CY < y + .5)) | (edge(head, -1, 0) & (CY < y + .5))
    im = over(im, crown, hair * .4 + rim * .7)
    im = over(im, head & ~crown & (CY < y), hair * 1.25)
    im = over(im, hand, skin * .85)
    return im


# ---- fireflies

FLY_ON = col('#F6FFA8')
FLY_HALO = col('#B4E04A')


@functools.lru_cache(maxsize=None)
def fireflies(art):
    """Each: (start x, start row, birth step, life in steps, rise a step, drift, phase). Most rise in the soft
    passage, a few at other times. They keep to the dark: over the lawn, the trees and the sky, never across the
    shell; on the face they rise above row 30 only in the side columns."""
    rng = np.random.RandomState(17 if art else 9)
    g = GEOM[art]
    out = []
    want = 30 if art else 20
    tries = 0
    while len(out) < want and tries < 40000:
        tries += 1
        early = len(out) % 4 == 3
        t0 = (rng.rand() * 14 + 30) % STEPS if early else SOFT[0] - 1 + rng.rand() * 6
        life = 9 + rng.rand() * 3 if not early else 8 + rng.rand() * 3
        kind = rng.choice(3, p=[.35, .35, .3] if art else [.5, .5, 0])
        if kind == 0:            # over the lawn, rising slowly
            x, y, rise = rng.rand() * 62 + 1, 53 + rng.rand() * 9, .3 + rng.rand() * .3
        elif kind == 1:          # up the sides, past the trees
            x = rng.rand() * 7 + .5 if rng.rand() < .5 else 63.5 - rng.rand() * 7
            y, rise = 40 + rng.rand() * 18, 1.2 + rng.rand() * .9
        else:                    # from the trees behind the shell, up into the sky
            x = 10 + rng.rand() * 44
            cx, ax, ay = rib_radius(g, 0)
            y = g['yb'] - ay * math.sqrt(max(0.0, 1 - ((x - cx) / ax) ** 2)) - 3.5
            rise = .8 + rng.rand() * .6
        drift = (rng.rand() - .5) * .4
        p = (x, y, t0, life, rise, drift, rng.rand() * 6.28)
        if not all(dark(art, *q[:2]) for q in path(p)):
            continue
        if any(math.hypot(o[0] - x, o[1] - y) < 4 and abs((o[2] - t0 + 16) % 32 - 16) < 4 for o in out):
            continue
        out.append(p)
    return out


def dark(art, x, y):
    """May a firefly's glow be here? Not over the shell or the stage, nor on the face beside the clock."""
    g = GEOM[art]
    cx, ax, ay = rib_radius(g, 0)
    if math.hypot((x - cx) / (ax + 2.5), min(0, y - g['yb'] - 4.5) / (ay + 2.5)) <= 1 and y <= g['yb'] + 5:
        return False
    return art or clear(x, y)


def clear(x, y):
    """On the face a fly's glow stays out of x 10-54 above row 28, with room for its halo."""
    return y >= 30.5 or x < 7.5 or x > 56.5


def fly_at(p, t):
    x0, y0, t0, life, rise, drift, ph = p
    s = (t - t0) % STEPS
    if s > life:
        return None
    u = s / life
    glow = math.sin(math.pi * u) ** 1.6
    return x0 + drift * s + .8 * math.sin(ph + s * .5), y0 - rise * s, glow


def path(p):
    return [q for q in (fly_at(p, t) for t in np.arange(0, STEPS, .25)) if q and q[2] > .02]


def draw_fly(im, x, y, a):
    """A soft glow: a bright core spread over the pixels round it by where it is, and a faint halo."""
    halo = np.clip(1 - np.hypot(CX - x, CY - y) / 2.4, 0, 1) ** 1.3 * .55 * a
    im = screen(im, FLY_HALO, halo)
    xi, yi = math.floor(x - .5), math.floor(y - .5)
    fx, fy = x - .5 - xi, y - .5 - yi
    for dx, dy, w in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
        put(im, xi + dx, yi + dy, FLY_ON, min(1, w * a * 1.5))
    return im


def flies(im, t, art):
    for p in fireflies(art):
        q = fly_at(p, t)
        if q:
            x, y, a = q
            im = draw_fly(im, x, y, a)
    return im


# ---- a frame

def frame(k, art):
    t = tau(k)
    im = sky(art)
    im = far_trees(im, 38.0 if art else 38.5)
    # the side trees: tall on the art version, kept to the side columns above row 28 on the face
    clip = None if art else ((CX < 10.5) | (CX > 54.5) | (CY > 28))
    im = tree(im, 4.0, 10 if art else 12, 52, 9.5, .3, 1, art, clip)
    im = tree(im, 60.0, 8 if art else 13, 52, 9.5, -.3, -1, art, clip)
    if art:
        im = tree(im, -2.0, 22, 50, 6, .2, 1, art)
    im = shell(im, t, art)
    im = orchestra(im, t, art)
    im = conductor(im, t, art)
    im = lawn(im, t, art)
    im = picnic(im, t, art)
    im = flies(im, t, art)
    im = child(im, t, art)
    out = {(x, y): hx(im[y, x]) for y in range(N) for x in range(N)}
    if not art:                                                # nothing beside the clock may change
        still = sky(False)
        for y in range(28):
            for x in range(10, 55):
                out[(x, y)] = hx(still[y, x])
    return out


def frames(art):
    return [frame(k, art) for k in range(FRAMES)]


KEEP = {INK} | {stops_colour(SKY, y).upper() for y in range(28)}


@functools.lru_cache(maxsize=None)
def prepare():
    return sk.settle({art: frames(art) for art in (False, True)}, KEEP)


def paint(v):
    sk.press(v, prepare()[v.art])


MOMENTS = (0, 7, 14, 19, 24, 30, 34, 42)

if __name__ == '__main__':
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, keep=KEEP, skies={'the night': SKY})
    for version in ('face', 'art'):
        sk.key_frames(SLUG, MOMENTS, version)
        sk.every_frame(SLUG, version)
    sk.panel_view(SLUG, MOMENTS)
    sk.finish(problems, code)
