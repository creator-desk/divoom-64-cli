"""symphony-under-stars: Symphony under the Stars, the third of Music III: Summer Festival. A summer concert in a
park on a deep-blue night with many quiet stars. Across the lawn stands a bandstand of our own: one deep arch,
wider than it is tall, in a thick cream-painted frame with a keystone, lit on its inner edge and shaded on its
outer edge and its right side, with a reveal that shows its depth and a plain back wall inside, lit warm from the
footlights and crossed by two slats of panelling. A low stage with footlights and two steps runs across its foot,
and a park lamp post stands at each side. On risers that step up to the back sits an orchestra, few and clear:
violins with their music stands on the left, their bows slanting together, a cello and a double bass on the
right, a horn behind, and two round copper timpani at the back. On a little podium at the front stands the
conductor, seen from behind: a round head of short hair, a black tailcoat with tails, white cuffs, the dark baton
with its lit tip, and wall all round his raised arms. Black park trees stand at the sides, and the lawn before the
stage is covered with picnic blankets in soft colours, people sitting and lying on them, a hamper, bottles and
paper cups. Near us on the right a small child on a rose blanket holds a breadstick.

The story, once a loop: frame 0 shows the baton high and the shell at its brightest. The music swells: the bows
move together in slow, even sweeps, the conductor's arms rise and fall, and a highlight runs along the baton each
time it lifts. The picnickers sway a little. At the climax the timpani roll, the conductor flings both arms high
and the shell's light swells a step. Then a soft passage: the light eases, and fireflies rise from the lawn, each a
soft glow that brightens and fades over many frames. The child, who watched the big gesture, lifts the breadstick
and copies it. The baton lifts again to where the loop began.

How it keeps calm: everything steps on the shared beat of three frames (two that may change, one that holds),
the light and the fireflies included; fireflies glide by fractions of a pixel and swell and fade slowly, so none
blinks. The face keeps the still starry sky behind the clock: the bandstand and the lawn lie below row 28, and
fireflies rise above it only in the side columns. The art version raises a larger arch with a low pediment into the
sky, adds a harp, a flute, a clarinet, a trumpet and a trombone on a second riser, and lets the fireflies rise
among the stars."""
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

GEOM = {  # the arch's centre, the stage's floor row, its outer half-width and height, the frame's thickness across
          # and at the crown, the depth of its inner reveal, the squareness of its shoulders, and a pediment
    False: dict(cx=32.0, yb=48.0, ax=23.5, ay=19.0, fw=3.0, fh=2.4, rv=1.4, sq=2.6, pediment=False, lamps=(5, 58)),
    True: dict(cx=32.0, yb=46.0, ax=29.0, ay=26.5, fw=4.2, fh=3.4, rv=2.4, sq=2.6, pediment=True, lamps=(3, 60)),
}


def arch_dims(g, k):
    """The arch's outline k: 0 the frame's outer edge, 1 its inner edge, 2 where the reveal meets the back wall
    (seen a little from the left, so the back wall sits a little to the right)."""
    if k == 0:
        return g['cx'], g['ax'], g['ay']
    if k == 1:
        return g['cx'], g['ax'] - g['fw'], g['ay'] - g['fh']
    return g['cx'] + .9, g['ax'] - g['fw'] - g['rv'] * 1.2, g['ay'] - g['fh'] - g['rv']


def arch_r(g, k):
    cx, ax, ay = arch_dims(g, k)
    return (np.abs(CX - cx) / ax) ** g['sq'] + (np.minimum(0, CY - g['yb']) / ay) ** 2


def arch(g, k):
    return (arch_r(g, k) <= 1) & (CY <= g['yb'] + .5)


def ring(m):
    """The pixels of a mask that touch something outside it (4-neighbours)."""
    inner = np.ones((N, N), bool)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        inner &= np.roll(np.roll(m, dy, 0), dx, 1)
    return m & ~inner


def grow(m, r=1):
    out = m.copy()
    for _ in range(r):
        nb = out.copy()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nb |= np.roll(np.roll(out, dy, 0), dx, 1)
        out = nb
    return out


def pediment(g):
    """A low pediment over the crown of the art version's arch: a shallow triangle and a small ball on top."""
    if not g['pediment']:
        return np.zeros((N, N), bool)
    top = g['yb'] - g['ay']
    return poly([(g['cx'] - 9.5, top + 1.6), (g['cx'] + 9.5, top + 1.6), (g['cx'], top - 2.6)])


@functools.lru_cache(maxsize=None)
def structure(art):
    """Where the bandstand stands, with room round it: fireflies keep out."""
    g = GEOM[art]
    m = arch(g, 0) | pediment(g) | ((CY > g['yb'] - 1) & (CY <= g['yb'] + 4) & (np.abs(CX - g['cx']) <= g['ax'] + 1))
    return grow(m, 3)


PAINT, PAINT_LIT, PAINT_SHADE = col('#EEDFC2'), col('#FFF6E0'), col('#7C7290')


def shell(im, t, art):
    g = GEOM[art]
    L = level(t)
    yb, cx = g['yb'], g['cx']
    # a soft warm glow on the night round the bandstand (on the face only below row 28)
    _, ax, ay = arch_dims(g, 0)
    d = (np.sqrt(arch_r(g, 0)) - 1) * min(ax, ay)
    halo = np.clip(1 - d / 5.0, 0, 1) ** 2 * (.08 + .1 * L) * (CY <= yb + 1)
    if not art:
        halo = halo * np.clip(CY - 28, 0, 1)
    im = screen(im, col('#FFB878'), halo)
    # the back wall: lit warm from the footlights to the players' heads, fading above to a dusky rose and blue
    wall_m = arch(g, 2)
    wcx, wax, way = arch_dims(g, 2)
    u = np.clip((yb - CY) / way, 0, 1)
    head = .55 if art else .62
    a = np.clip(u / head, 0, 1)[..., None]
    b = np.clip((u - head) / (1 - head), 0, 1)[..., None]
    warm = col('#FFE4A4') * (1 - a) + col('#F0AE78') * a
    cool = col('#DC9C84') * (1 - b) + col('#6C5A88') * b
    wall = np.where((u <= head)[..., None], warm, cool) * (.6 + .4 * L)
    wall = wall * (1 - .14 * (np.abs(CX - wcx) / wax) ** 2)[..., None]
    im = np.where(wall_m[..., None], wall, im)
    # two slats of wooden panelling, a shallow fan from below the stage
    for ang in (-34, 34):
        r = math.radians(ang)
        dist = np.abs((CX - cx) * math.cos(r) + (CY - (yb + 10)) * math.sin(r))
        slat = wall_m & (dist < .5) & (CY < yb - 1)
        im = over(im, slat, col('#9A6440') * (.6 + .4 * L), .35)
    # the reveal: the arch's depth, lit on the left, in shadow on the right, darker at the top
    rev = arch(g, 1) & ~wall_m
    side = np.clip((CX - cx) / ax, -1, 1)
    up = np.clip((yb - CY) / ay, 0, 1)
    t_ = ((side + 1) / 2)[..., None]
    rc = col('#F4D6A6') * (1 - t_) + col('#5E4A62') * t_
    rc = rc * (1 - .3 * up)[..., None] * (.75 + .25 * L)
    im = np.where(rev[..., None], rc, im)
    # the frame: cream paint, a lit inner edge, a shaded outer edge, the right side in shadow
    frame_m = arch(g, 0) & ~arch(g, 1)
    tone = (.9 - .22 * np.clip(side, 0, 1))[..., None]
    fc = PAINT * tone * (.82 + .18 * L)
    im = np.where(frame_m[..., None], fc, im)
    inner_edge = frame_m & grow(arch(g, 1)) 
    im = over(im, inner_edge, PAINT_LIT * (.85 + .15 * L) * (1 - .12 * np.clip(side, 0, 1))[..., None])
    outer_edge = ring(arch(g, 0)) & frame_m
    im = over(im, outer_edge, PAINT_SHADE)
    im = over(im, outer_edge & (CX > cx + 2), col('#4E4866'))
    # a keystone at the crown
    top = yb - ay
    ks = (np.abs(CX - cx) <= 1.6) & (CY > top) & (CY <= top + g['fh'] + .6)
    im = over(im, ks, PAINT_LIT * (.9 + .1 * L))
    im = over(im, ks & (CX > cx + .5), PAINT * .8)
    # the pediment and its ball (art version)
    pm = pediment(g)
    if pm.any():
        im = over(im, pm, PAINT * .86)
        im = over(im, pm & (CX > cx), PAINT * .7)
        im = over(im, pm & edge(pm, 0, -1) & (CX <= cx + .5), PAINT_LIT)
        im = over(im, ring(pm) & (CY > top + 1), PAINT_SHADE)
        put(im, cx - .5, top - 3.4, PAINT_LIT)
    # the stage: a lit floor inside, a lit front edge with footlights, a dark skirt and steps down at the middle
    half = ax + .5
    floor = (CY > yb - 1) & (CY <= yb) & (np.abs(CX - cx) <= half)
    im = over(im, floor, col('#C08A5A') * (.7 + .3 * L))
    lip = (CY > yb) & (CY <= yb + 1) & (np.abs(CX - cx) <= half)
    im = over(im, lip, col('#EAC890') * (.7 + .3 * L))
    skirt = (CY > yb + 1) & (CY <= yb + 3) & (np.abs(CX - cx) <= half)
    im = over(im, skirt, col('#16182A'))
    im = over(im, skirt & (CY <= yb + 2), col('#262840'))
    for x in np.arange(cx - half + 3, cx + half - 2, 4.0):
        if abs(x - cx) > 5:
            put(im, x, yb + 1, col('#FFF0B8') * (.85 + .15 * L))
    for j, w in ((2, 5.5), (3, 6.5)):                # two steps down to the lawn
        st = (CY > yb + j - 1) & (CY <= yb + j) & (np.abs(CX - cx) <= w)
        im = over(im, st, col('#4A3A40'))
        im = over(im, st & ((np.abs(CX - cx) > w - 1)), col('#2A2232'))
    im = over(im, (CY > yb + 1) & (CY <= yb + 2) & (np.abs(CX - cx) <= 5.5), col('#8A7070') * (.7 + .3 * L))
    im = over(im, (CY > yb + 2) & (CY <= yb + 3) & (np.abs(CX - cx) <= 6.5), col('#6A5660') * (.7 + .3 * L))
    return im


def lamp_posts(im, art):
    """Two park lamp posts before the bandstand, their lanterns lit warm and steady."""
    g = GEOM[art]
    top = 33 if art else 36
    for x in g['lamps']:
        im = over(im, (np.abs(CX - (x + .5)) <= .5) & (CY > top + 2) & (CY <= 53), col('#121A20'))
        im = over(im, (np.abs(CX - (x + .5)) <= 1.5) & (CY > 52) & (CY <= 53), col('#121A20'))
        im = screen(im, col('#FFC880'), np.clip(1 - np.hypot(CX - x - .5, CY - top - 1.5) / 4.5, 0, 1) ** 1.5 * .35)
        for p, c in (((x - 1, top - 1), '#1A2228'), ((x, top - 1), '#1A2228'), ((x + 1, top - 1), '#1A2228'),
                     ((x, top - 2), '#2A3238'), ((x - 1, top), '#FFE2A0'), ((x, top), '#FFF4D0'),
                     ((x + 1, top), '#FFD890'), ((x - 1, top + 1), '#F0C070'), ((x, top + 1), '#FFE6A8'),
                     ((x + 1, top + 1), '#E0A860'), ((x, top + 2), '#1A2228')):
            put(im, *p, col(c))
    return im


# ---- the orchestra: small players known by their instruments

SKIN = ['#F0BC96', '#C88A60', '#8C5434', '#E0A47A', '#5E3422', '#D49A70', '#A86A44']
HAIR = ['#2A1C18', '#5A3420', '#141014', '#8A8484', '#B07A3A', '#3A2418', '#D8D0C4']

SPRITES = {  # facing us, the top of the head at the top left's second column
    'violin': ['.HH...', '.FF...', 'kkkVvn', 'KKKvV.', 'KKK...', '.L.L..'],
    'cello': ['.HH.n', '.FF.n', 'kkkVv', 'KKVVv', '.KVVv', '..VVv', '...v.'],
    'bass': ['.HH..n', '.FF..n', 'kkkkVv', 'KKKVVv', 'KKKVVv', '.L.VVv', '.L..v.'],
    'trumpet': ['.HH...g', '.FFGGGY', 'kkkk..g', 'KKKK...', 'KKKK...'],
    'horn': ['.HH..', '.FF..', 'kkkk.', 'YGGKK', 'YgGKK'],
    'trombone': ['.HH.', '.FF.', 'kGkk', 'KGKK', 'KGKK', '.Y..'],
    'flute': ['.HH....', '.FFSSSS', 'kkkk...', 'KKKK...', 'KKKK...'],
    'clarinet': ['.HH.', '.FF.', 'kDkk', 'KDKK', 'KSKK'],
    'plain': ['.HH.', '.FF.', 'kkkk', 'KKKK', 'KKKK'],
}
WOOD = {'V': '#C06A2C', 'v': '#7A3A1A', 'n': '#3A2014', 'G': '#F0B838', 'g': '#B07820', 'Y': '#FFEC9A',
        'S': '#E8ECF4', 'D': '#2A2028', 'K': '#15131F', 'k': '#3A3448', 'L': '#0E0C16'}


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
                c = col(WOOD[ch]) * (lit if ch not in 'KLkn' else 1)
            put(im, x - 1 + q, y + j, c)
    pale = col('#F6ECD4') * lit
    if kind == 'violin':        # the bow, dark on the wall, rises from the strings and slides along its length
        a = (-1.0, 0.0, 1.0)[bow]
        for s in range(4):
            u = a + s
            put(im, x + 3.4 + .75 * u, y + 2.2 - u, col('#3A261C') if u >= 0 else pale)
    elif kind == 'cello':
        for s in range(3):
            put(im, x - 1 + bow + s, y + 4, pale)
    elif kind == 'bass':
        for s in range(3):
            put(im, x + 1 + bow + s, y + 4, pale)
    return im


def stand(im, x, y, L):
    """A music stand, its page lit by the stage light: a pale desk three wide on a thin stem."""
    for q in range(3):
        put(im, x + q, y, col('#FFF4D8') * (.8 + .2 * L))
    put(im, x, y + 1, col('#2A2430'))
    put(im, x + 1, y + 1, col('#2A2430'))
    put(im, x + 2, y + 1, col('#2A2430'))
    put(im, x + 1, y + 2, col('#2A2430'))
    put(im, x + 1, y + 3, col('#2A2430'))
    return im


def timpani(im, x, y, L, t, roll):
    """Two round copper drums with pale heads and their player behind, the mallets taking turns on the roll."""
    lit = .8 + .2 * L
    im = player(im, x + 4, y - 4, 1, L, 'plain')
    for kx, w in ((x, 5), (x + 5, 5)):
        for q in range(w):
            put(im, kx + q, y, col('#F6ECD8') * lit * (1.08 if roll else 1))
            put(im, kx + q, y + 1, (col('#E89048') if q < 2 else col('#C06A30') if q < 4 else col('#8A4420')) * lit)
            if 0 < q < w - 1:
                put(im, kx + q, y + 2, (col('#B85E2A') if q < 3 else col('#7A3A1A')) * lit)
            if q == 2:
                put(im, kx + q, y + 3, col('#3A2418'))
    up_l = roll and t % 2 == 0
    up_r = roll and t % 2 == 1
    for mx, up in ((x + 3, up_l), (x + 6, up_r)):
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


LAYOUT = {  # risers (top row, x from, x to), timpani, harp, music stands, rows of players (head row, [(x, what)]),
            # back first; the middle stays clear round and above the conductor
    False: dict(risers=[(40, 18, 47)], timpani=(37, 39), stands=[(19, 45), (43, 45)],
                rows=[(36, [(22, 'horn')]),
                      (42, [(17, 'violin'), (23, 'violin'), (41, 'cello'), (46, 'bass')])]),
    True: dict(risers=[(32, 21, 45), (38, 15, 51)], timpani=(37, 30), harp=(14, 33), stands=[(21, 43), (25, 43),
                                                                                              (42, 43)],
               rows=[(27, [(24, 'trombone')]),
                     (33, [(21, 'flute'), (39, 'clarinet'), (43, 'trumpet')]),
                     (40, [(20, 'violin'), (25, 'violin'), (40, 'cello'), (45, 'cello'), (50, 'bass')])]),
}


def orchestra(im, t, art):
    L = level(t)
    roll = CLIMAX[0] <= t <= CLIMAX[2]
    b = bow_at(t)
    lay = LAYOUT[art]
    inside = arch(GEOM[art], 2)
    for y0, x0, x1 in lay['risers']:                 # risers that step up to the back
        m = (CY > y0) & (CY <= GEOM[art]['yb']) & (CX > x0) & (CX <= x1 + 1) & inside
        im = np.where(m[..., None], im * .8 + col('#5A3424') * .08, im)       # the riser's front, a step in shade
        im = over(im, m & (CY <= y0 + 1), col('#E8C48E') * (.7 + .3 * L))
        im = over(im, m & (CY > y0 + 1) & (CY <= y0 + 2), col('#8A5A3A') * (.7 + .3 * L), .6)
    im = timpani(im, *lay['timpani'], L, t, roll)
    if 'harp' in lay:
        im = harp(im, *lay['harp'], L)
    n = 0
    for y, players in lay['rows']:
        for x, kind in players:
            im = player(im, x, y, n, L, kind, b)
            n += 1
    for x, y in lay['stands']:
        im = stand(im, x, y, L)
    return im


# ---- the conductor, from behind, on a little podium at the front of the stage

POSES = {  # (left hand, right hand, baton tip) from the shoulders' middle; the right hand holds the baton
    'high': ((-4.6, -4.4), (4.6, -4.4), (5.6, -8.6)),
    'mid': ((-7.2, -1.4), (7.2, -1.4), (5.7, -5.4)),
    'low': ((-7.8, 2.4), (7.8, 2.4), (7.0, -1.8)),
    'wide': ((-6.6, -3.4), (6.6, -3.4), (6.9, -7.8)),
    'cut': ((-8.0, -.4), (8.0, -.4), (6.8, -4.4)),
    'soft': ((-6.8, 4.2), (6.8, 4.2), (6.7, .0)),
    'soft2': ((-7.1, 3.8), (7.1, 3.8), (6.8, -.4)),
}
RANK = {'low': 0, 'soft': 0, 'soft2': 1, 'cut': 1, 'mid': 1, 'high': 2, 'wide': 3}
TIMELINE = [(0, 'high'), (3, 'mid'), (5, 'low'), (7, 'mid'), (9, 'high'), (11, 'mid'), (12, 'wide'), (15, 'cut'),
            (17, 'soft'), (20, 'soft2'), (23, 'soft'), (26, 'soft2'), (28, 'mid'), (30, 'high'), (STEPS, None)]
MAESTRO = {False: (32.0, 41.6, .82), True: (32.0, 39.4, .9)}    # the shoulders' middle and the size


def pose(t):
    return sk.pose_at(TIMELINE, t % STEPS)


BONE = 3.0                          # an upper arm, and a forearm to the hand, at size 1


def elbow_of(sh, hand, bone):
    """The conductor's elbow: the two bones never change length, and it is on the lower side."""
    dx, dy = hand[0] - sh[0], hand[1] - sh[1]
    far = math.hypot(dx, dy)
    if far > 2 * bone:
        raise ValueError(f'the hand at {hand} is {far:.1f} from the shoulder, the arm is {2 * bone:.1f}')
    bend = math.sqrt(bone ** 2 - far ** 2 / 4) / far * (1 if dx > 0 else -1)
    return sh[0] + dx / 2 - dy * bend, sh[1] + dy / 2 + dx * bend


def conductor(im, t, art):
    g = GEOM[art]
    L = level(t)
    sx, sy, s = MAESTRO[art]
    name, into, _ = pose(t)
    pod = (np.abs(CX - sx) <= 3.5) & (CY > g['yb'] - 1.6) & (CY <= g['yb'] + .5)
    im = over(im, pod, col('#3A2418'))
    im = over(im, pod & tops(pod), col('#9A6A40') * (.7 + .3 * L))
    foot = g['yb'] - 1.8
    legs = seg(sx - 1.0 * s, sy + 5 * s, sx - 1.1 * s, foot, 1.5 * s) | seg(sx + 1.0 * s, sy + 5 * s, sx + 1.1 * s, foot, 1.5 * s)
    coat = poly([(sx - 3.1 * s, sy + .8), (sx - 1.5 * s, sy - .4), (sx + 1.5 * s, sy - .4), (sx + 3.1 * s, sy + .8),
                 (sx + 2.6 * s, sy + 5.0 * s), (sx + 1.5 * s, sy + 7.2 * s), (sx + .3, sy + 5.0 * s),
                 (sx - .3, sy + 5.0 * s), (sx - 1.5 * s, sy + 7.2 * s), (sx - 2.6 * s, sy + 5.0 * s)])
    head = disc(sx, sy - 2.9 * s, 1.7 * s)
    lh, rh, tip = POSES[name]
    hl = (sx + lh[0] * s, sy + lh[1] * s)
    hr = (sx + rh[0] * s, sy + rh[1] * s)
    tp = (sx + tip[0] * s, sy + tip[1] * s)
    sl, sr = (sx - 2.4 * s, sy + .5), (sx + 2.4 * s, sy + .5)

    def arm(sh, hand):
        el = elbow_of(sh, hand, BONE * s)
        wrist = (hand[0] - (hand[0] - el[0]) * .45, hand[1] - (hand[1] - el[1]) * .45)
        return seg(*sh, *el, 1.6 * s) | seg(*el, *wrist, 1.4 * s), wrist
    (al, cl), (ar, cr) = arm(sl, hl), arm(sr, hr)
    body = legs | coat | al | ar
    im = over(im, body, col('#100E18'))
    im = over(im, (tops(coat) | edge(body, -1, 0) | edge(body, 1, 0)) & ~legs, col('#34303E'))
    for x, y in (cl, cr):
        put(im, x - .5, y - .5, col('#F2ECE2') * (.85 + .15 * L))
    im = over(im, disc(*hl, .7) | disc(*hr, .7), col('#EAB894') * (.85 + .15 * L))
    # a bare round head of short dark hair, the ears and the nape showing, a white collar under it
    put(im, sx - .5, sy - .8, col('#F2ECE2') * (.85 + .15 * L))
    put(im, sx + .5, sy - .8, col('#F2ECE2') * (.85 + .15 * L))
    im = over(im, head, col('#3A2A24'))
    im = over(im, seg(sx, sy - 2.9 * s + 1.2 * s, sx, sy - .6, 1.2) & ~head, col('#C88A6A') * (.8 + .2 * L))
    im = over(im, head & tops(head), col('#7A5A48') * (.85 + .15 * L))
    im = over(im, disc(sx - 1.8 * s, sy - 2.6 * s, .5) | disc(sx + 1.8 * s, sy - 2.6 * s, .5), col('#C88A6A') * (.8 + .2 * L))
    # the baton, dark on the lit wall, its tip catching the light; a highlight runs along it as it lifts
    bat = seg(*hr, *tp, .95) & ~disc(*hr, .6)
    im = over(im, bat, col('#2E2834'))
    put(im, *tp, col('#E8E2DA') * (.85 + .15 * L))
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
            cx, ax, ay = arch_dims(g, 0)
            y = g['yb'] - ay * math.sqrt(max(0.0, 1 - (abs(x - cx) / ax) ** g['sq'])) - (8.0 if g['pediment'] and abs(x - cx) < 10 else 4.5)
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
    """May a firefly's glow be here? Not over the bandstand, nor on the face beside the clock."""
    xi, yi = int(round(x - .5)), int(round(y - .5))
    if 0 <= xi < N and 0 <= yi < N and structure(art)[yi, xi]:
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
    im = lamp_posts(im, art)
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
