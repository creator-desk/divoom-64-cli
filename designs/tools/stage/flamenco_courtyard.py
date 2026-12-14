"""flamenco-courtyard: Flamenco, the sixth of Music III: Summer Festival. A small courtyard of our own in Andalusia
on a summer night: whitewashed walls with a dado of blue-and-yellow tiles patterned in small lozenges, a plain
horseshoe-arched doorway into the dark house, a small round fountain trickling before it, an orange tree in the
corner with its fruit glowing, and one iron lantern on the wall that throws a single pool of warm light. Above,
the still night sky and a few stars.

The people: in the pool of light one dancer, large and clear, in a long red dress with ruffled tiers and a
train, her hair in a low bun, one arm curved high over her head and the other hand at her hip. At the side in
the shadow a guitarist on a rush chair, bent over his guitar. Under the orange tree two people sit clapping
the time (palmas): an older man in a flat cap and a woman in a green fringed shawl. On the wall top a tabby
cat watches.

The story, once a loop: frame 0 shows the dancer still, at the top of a phrase. The guitar begins its strum,
the clappers take up the rhythm, and her heels strike a quick pattern: only her feet and the hem move while
the body holds and her raised wrist turns slowly. She turns once, the train sweeping round her in a wide red
curve, stamps with both arms high on the last accent, and holds; the cat flicks its tail exactly then. Then
one arm comes down to her hip and the still pose returns where the loop began. The fountain trickles all the
while and the lantern's light is steady.

How it keeps calm: everything moves on the shared beat of three frames (two that may change and one that
holds), so nothing goes there, back and there again inside half a second.

The face keeps the still night sky behind the clock: the courtyard wall's top runs under the date and the
dancer's raised hand stays below row 28, and the stars keep to the side columns. The art version raises the wall,
the arch and the orange tree into the sky, hangs two blue pots of geraniums on the wall, makes the dancer larger
and lets the stars across the whole sky."""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import N, INK, rgb, hexc, mix, stops_colour  # noqa: E402

SLUG = 'flamenco-courtyard'
FRAMES = 48
SPEED = 200
META = {"title": "Flamenco", "category": "creative",
        "description": "A flamenco dancer in a red dress turns in the lamplight of a tiled courtyard at night, "
                       "with a guitarist, two people clapping, an orange tree and a fountain. "
                       "#music #flamenco #pixelart"}

SKY = [(0, '#05081A'), (10, '#080D24'), (20, '#0C122E'), (28, '#111836')]
ART_SKY = [(0, '#05081A'), (8, '#090E26'), (14, '#0E1432')]


def tau(k):
    """The shared beat: two frames that may change, then one that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def col(h):
    return np.array(rgb(h), float) / 255.0


def hx(c):
    return hexc(np.clip(c, 0, 1) * 255)


YY, XX = np.mgrid[0:N, 0:N].astype(float)
CX, CY = XX + .5, YY + .5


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


def curve(points, steps=8):
    """A smooth line through the points (Catmull-Rom), as a list of points."""
    pts = [points[0]] + list(points) + [points[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = (np.array(p, float) for p in pts[i - 1:i + 3])
        for j in range(steps):
            t = j / steps
            out.append(tuple(.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                                   + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)))
    out.append(tuple(points[-1]))
    return out


def stroke(points, w0, w1=None):
    """A thick line along points, its width going from w0 to w1."""
    w1 = w0 if w1 is None else w1
    m = np.zeros((N, N), bool)
    n = max(1, len(points) - 1)
    for i, (a, b) in enumerate(zip(points, points[1:])):
        m |= seg(a[0], a[1], b[0], b[1], w0 + (w1 - w0) * i / n)
    return m


class Canvas:
    """Albedo colours and what each pixel is, before the light: kind 0 sky (fixed), 1 surface, 2 emissive,
    3 figure (takes a rim of light on the side towards the lantern)."""

    def __init__(self):
        self.im = np.zeros((N, N, 3))
        self.kind = np.zeros((N, N), int)
        self.fig = np.zeros((N, N), int)        # which figure a pixel belongs to (0 none)
        self.boost = np.zeros((N, N))           # extra light, painted by hand

    def paint(self, mask, c, kind=1, fig=0, boost=None):
        c = col(c) if isinstance(c, str) else c
        self.im[mask] = c
        self.kind[mask] = kind
        self.fig[mask] = fig
        if boost is not None:
            self.boost[mask] = boost

    def put(self, x, y, c, kind=1, fig=0):
        if 0 <= x < N and 0 <= y < N:
            self.im[y, x] = col(c)
            self.kind[y, x] = kind
            self.fig[y, x] = fig

    def sprite(self, rows, legend, x0, y0, fig=0, flip=False):
        w = max(len(r) for r in rows)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend and legend[ch] is not None:
                    c, kind = legend[ch] if isinstance(legend[ch], tuple) else (legend[ch], 1)
                    self.put(x0 + (w - 1 - i if flip else i), y0 + j, c, kind, fig)


# ---- the layout: the face and the art version differ in the wall's height, the arch's and the tree's

FLOOR = 50                       # the back wall's foot
LAY = {
    False: dict(top=26, arch=(23.0, 30.0, 6.4), lamp=(44, 31), tree=(59.0, 26.0), dx=36, dy=61, ds=1.0, cat=(0, 26)),
    True: dict(top=13, arch=(23.0, 20.0, 7.4), lamp=(44, 26), tree=(59.0, 16.0), dx=36, dy=62, ds=1.18, cat=(0, 13)),
}

AMB = np.array([.26, .29, .48])          # the night's own light, blue
WARM = np.array([1.20, .94, .62])        # the lantern's


def lamp_light(art):
    """How much of the lantern's light reaches each pixel of the walls and floor."""
    lx, ly = LAY[art]['lamp']
    dy = CY - ly - 3.5
    d = np.hypot(CX - lx - 2.5, dy * np.where(dy < 0, 1.5, .8))
    wall = np.clip(1 - d / 16, 0, 1) ** 1.6 * .85
    pool = np.clip(1 - np.hypot((CX - 37) / 22, (CY - 57.5) / 7.5), 0, 1) ** 1.2 * .95
    pool *= CY > FLOOR
    return np.maximum(wall, pool)


def figure_light(art):
    """The lantern's light on people, who stand in the pool: by their distance from it."""
    lx, ly = LAY[art]['lamp']
    d = np.hypot(CX - lx - 2.5, (CY - ly - 6) * .8)
    return .22 + np.clip(1 - d / 32, 0, 1) ** 1.1 * 1.0


# ---- the courtyard

def sky(cv, art):
    stops = ART_SKY if art else SKY
    for y in range(N):
        cv.im[y, :] = col(stops_colour(stops, y))
    cv.kind[:] = 0
    stars = [(3, 3), (8, 11), (58, 4), (62, 13), (13, 2), (51, 9), (24, 4), (40, 2), (33, 8), (46, 6)]
    for x, y in stars:
        if y < LAY[art]['top'] - 1 and (art or not 10 <= x <= 54):     # none behind the clock on the face
            cv.im[y, x] = col('#8C96C8') if (x + y) % 3 else col('#D8DCF0')


def wall(cv, art):
    top = LAY[art]['top']
    m = (CY > top) & (CY < FLOOR)
    cv.paint(m, '#EAE2D2')
    rng = np.random.RandomState(4)
    # lime-wash: faint uneven patches
    tex = rng.rand(N, N)
    cv.im[m] = cv.im[m] * (1 - .035 * tex[m][..., None])
    # the coping along the wall top: a row of half-round terracotta tiles
    for x in range(N):
        cv.put(x, top - 1, '#B85A34' if x % 3 else '#8C3E26')
        cv.put(x, top, '#7A321E' if x % 3 != 1 else '#5A2416')
    cv.paint((CY > top + 1) & (CY < top + 2.5), '#CFC6B4')          # the wall's shadow under the coping


TILE = ['..YY..',
        '.YwwY.',
        '..YY..',
        'b....b']


def dado(cv, art):
    """Tiles from row 41 to the floor: an ochre border, then small lozenges in half-drop on cobalt."""
    y0 = 41
    for x in range(N):
        cv.put(x, y0, '#E2A23A')
        cv.put(x, y0 + 1, '#1E3A92')
        cv.put(x, FLOOR - 1, '#1A2E70')
        for y in range(y0 + 2, FLOOR - 1):
            j = y - (y0 + 2)
            row = (j // 4)
            i = (x + 3 * (row % 2)) % 6
            ch = TILE[j % 4][i]
            c = {'Y': '#E8B040', 'w': '#F2ECDC', 'b': '#3C62C8'}.get(ch, '#2A4AA8')
            cv.put(x, y, c)


def arch(cv, art):
    """A plain horseshoe arch into the dark house: the circle runs a little below its middle, the jambs are
    narrower than it, and a thin ochre band follows the opening."""
    ax, atop, r = LAY[art]['arch']
    cy = atop + r
    jw = r * .82
    hole = (disc(ax, cy, r) & (CY < cy + r * .55)) | ((np.abs(CX - ax) <= jw) & (CY >= cy) & (CY < FLOOR + .5))
    band = (disc(ax, cy, r + 1.3) & (CY < cy + r * .62)) | ((np.abs(CX - ax) <= jw + 1.2) & (CY >= cy) & (CY < FLOOR + .5))
    cv.paint(band & ~hole, '#D8A050')
    # the dark inside: a deep warm brown, a little lighter low down where a step catches faint light
    cv.paint(hole, '#120A0E', kind=2)
    inner = hole & (CY > FLOOR - 4)
    cv.im[inner] = col('#1E1218')
    sill = hole & (CY > FLOOR - 1)
    cv.paint(sill, '#3A2622', kind=1)


def floor(cv, art):
    """Terracotta tiles in perspective, with faint joints."""
    m = CY > FLOOR
    cv.paint(m, '#A8603E')
    for y in range(FLOOR, N):
        d = (y - FLOOR) / (N - FLOOR)
        joint_y = int(((y - FLOOR) ** 1.35) / 3.2) != int(((y + 1 - FLOOR) ** 1.35) / 3.2)
        for x in range(N):
            xv = 32 + (x + .5 - 32) / (.35 + .65 * d)        # the column's place on the floor's own grid
            if joint_y or int(xv / 5.2) != int((xv + 1 / (.35 + .65 * d)) / 5.2):
                cv.im[y, x] = cv.im[y, x] * .78
    cv.im[FLOOR] = col('#6A3A2A')                           # the wall's foot in shadow


LANTERN = ['..k..',
           '.kkk.',
           'kgggk',
           'kgGgk',
           'kgGgk',
           'kgggk',
           '.kkk.',
           '..k..']


POT = ['.rRr.r.', 'rRrrRrr', '.rgrRg.', 'ggggggg', '.bbBbb.', '.bBBBb.', '..bbb..']


def pots(cv, art):
    """In the art version, two blue pots of red geraniums hung on the wall, as in the courtyards of the south."""
    if not art:
        return
    legend = {'r': '#C82838', 'R': '#F05848', 'g': '#2E6A34', 'b': '#2A4CA8', 'B': '#5A80D8'}
    for px, py in ((3, 20), (9, 25)):
        cv.put(px + 3, py - 1, '#2A2224')                      # the hook
        cv.sprite(POT, legend, px, py)


def lantern(cv, art):
    """An iron lantern on a curled bracket: tapered glass between two dark side frames, a cap and a finial."""
    lx, ly = LAY[art]['lamp']
    for x, y in ((lx + 5, ly - 2), (lx + 4, ly - 2), (lx + 3, ly - 2), (lx + 2, ly - 2), (lx + 2, ly - 1)):
        cv.put(x, y, '#241A1C')
    cv.put(lx + 5, ly - 3, '#241A1C')
    cv.put(lx + 5, ly - 1, '#241A1C')
    legend = {'k': ('#1E1618', 1), 'g': ('#FFC25A', 2), 'G': ('#FFF0B8', 2)}
    cv.sprite(LANTERN, legend, lx, ly - 1)


def tree(cv, art, light):
    """The orange tree in the corner: a dark canopy of leaf clumps, its fruit glowing where the lamp reaches."""
    tx, ttop = LAY[art]['tree']
    rng = np.random.RandomState(11)
    trunk = stroke([(tx, FLOOR - 1), (tx - .3, 40), (tx + .6, 34)], 2.2, 1.6)
    cv.paint(trunk, '#4A3024')
    bottom = 40.0
    clumps = []
    cx0 = tx
    for i in range(26):
        u = rng.rand()
        y = ttop + 2 + u * (bottom - ttop - 4)
        half = 8.5 * math.sin(math.pi * min(1, .25 + .85 * u)) + 2
        x = cx0 + (rng.rand() * 2 - 1) * half
        clumps.append((x, y, 2.2 + rng.rand() * 1.6))
    canopy = np.zeros((N, N), bool)
    for x, y, r in clumps:
        canopy |= disc(x, y, r, 1.1)
    cv.paint(canopy, '#2E5A34')
    # each clump lit on its upper left, darker at its foot
    for x, y, r in clumps:
        cv.paint(canopy & disc(x - .8, y - .9, r * .65, 1.1), '#4C7C3C')
    for x, y, r in clumps:
        cv.paint(canopy & disc(x, y, r, 1.1) & ~disc(x, y - .9, r, 1.1), '#1C3A26')
    fruit = [(tx - 6, ttop + 9), (tx - 3, ttop + 5), (tx - 8, ttop + 14), (tx + 2, ttop + 8), (tx - 1, ttop + 13),
             (tx + 5, ttop + 12), (tx - 5, ttop + 18), (tx + 1, ttop + 17), (tx + 6, ttop + 4)]
    for x, y in fruit:
        x, y = int(x), int(y)
        if x + 1 < N and canopy[y, x]:
            cv.put(x, y, '#F08A1C')
            cv.put(x + 1, y, '#F08A1C')
            cv.put(x, y + 1, '#C05A14')
            cv.put(x + 1, y + 1, '#D06A18')
            cv.boost[y, x] = cv.boost[y, x + 1] = .55


def fountain(cv, art, t):
    """A small round fountain before the arch: a low basin, a stem and a little bowl that brims over. The
    water falls in drops, four rows apart, one row a moment, and rings spread where they land."""
    fx, fy = 23.0, 50.6                       # the basin's middle
    basin = disc(fx, fy, 6.6, 3.0)
    front = (np.abs(CX - fx) <= 6.4) & (CY > fy) & (CY < fy + 2.6)
    cv.paint(front, '#B8A890', boost=.15)
    cv.paint(front & (CY > fy + 1.6), '#8A7A68')
    cv.paint(basin, '#E8DCC4', boost=.2)
    water = disc(fx, fy - .1, 5.4, 3.3)
    cv.paint(water, '#2A4470')
    cv.paint(water & (CY < fy - .6), '#3A5C88')
    stem = (np.abs(CX - fx) <= 1.0) & (CY > fy - 6) & (CY < fy)
    cv.paint(stem, '#C8BCA6', boost=.15)
    bowl = disc(fx, fy - 6.4, 3.2, 3.0)
    cv.paint(bowl, '#E8DCC4', boost=.2)
    cv.paint(disc(fx, fy - 6.9, 2.0, 3.6), '#5A86B8', 2)
    cv.put(int(fx) - 1, int(fy - 9), '#A8D4F0', 2)                 # the little jet
    cv.put(int(fx) - 1, int(fy - 8), '#7AAAD8', 2)
    for x in (int(fx) - 4, int(fx) + 3):
        for y in range(int(fy) - 6, int(fy)):
            ph = (y - t) % 4
            if ph == 0:
                cv.put(x, y, '#C8ECFF', 2)
            elif ph == 1:
                cv.put(x, y, '#5A8ABC', 2)
        if t % 4 < 2:
            r = t % 4
            cv.put(x - 1 - r, int(fy) - 1, '#7AA8D8', 2)
            cv.put(x + 1 + r, int(fy) - 1, '#7AA8D8', 2)


# ---- people

SKIN = {'dancer': ('#C8875C', '#8E5638', '#E8AA7C'), 'guitar': ('#9A6040', '#6A3E28', '#BC7E56'),
        'old': ('#B87A56', '#8A5A3E', '#D49C78'), 'woman': ('#6E4230', '#4C2A1E', '#8E5A40')}

# The dancer's head, 6 wide, looking to her left (our right); h hair, H lit hair, s skin, z shade, e eye, m mouth,
# b the low bun, f a red flower in the bun.
D_HEAD = {
    'three': ['..hhh.', '.hhhHH', 'bhhsss', 'bhsses', 'bbhsss', '..hsm.', '...zs.'],
    'right': ['..hhh.', '.hhhhH', 'bhhhss', 'bbhhse', 'bbhsss', '..hhm.', '...zs.'],
    'back': ['..hhh.', '.hhhHh', '.hhhhH', '.hhhhh', '.bbbb.', '.bbbb.', '..zz..'],
    'left': ['.hhh..', 'HHhhh.', 'ssshhb', 'esshhb', 'ssshbb', '.mshh.', '.sz...'],
}
D_HEAD_ART = {
    'three': ['..hhhh.', '.hhhhHH', 'bhhhsss', 'bhhssEs', 'bbhssss', 'bbhhssm', '...hss.', '....zs.'],
    'right': ['..hhhh.', '.hhhhhH', 'bhhhhss', 'bbhhhsE', 'bbhhsss', 'bbhhhsm', '...hhs.', '....zs.'],
    'back': ['..hhhh.', '.hhhhHh', '.hhhhhH', '.hhhhhh', '.hhhhhh', '.bbbbb.', '.bbbbb.', '..zzz..'],
    'left': ['.hhhh..', 'HHhhhh.', 'ssshhhb', 'Esshhbb', 'ssshhbb', 'msshhbb', '.sshh..', '.sz....'],
}

RED = {'m': '#D02030', 'd': '#8C1424', 'l': '#F04A3A', 't': '#FFB0A0', 'T': '#E07A70'}


def P(x, y, s, p):
    return (x + p[0] * s, y + p[1] * s)


# The dancer's poses, in pixels from her feet's middle at the face's size. body: 'front' or 'side'.
# arms: [(points of the arm, sleeve end index)]; feet: [(x, raised)]; hem: (left x, right x, tilt);
# train: points along the floor from the hem out; head: key into D_HEAD.
RAISED = [(-2.6, -19.6), (-5.6, -24.2), (-5.0, -28.6), (-2.4, -30.8), (-.2, -30.6)]
RAISED_B = [(-2.6, -19.6), (-5.6, -24.2), (-5.2, -28.8), (-3.0, -31.0), (-1.6, -31.4)]
HIP = [(2.6, -19.4), (5.2, -16.8), (2.6, -14.4)]
UP_L = [(-2.6, -19.6), (-5.8, -23.6), (-5.6, -28.2), (-4.4, -30.8), (-3.6, -31.6)]
UP_R = [(2.6, -19.6), (5.8, -23.8), (5.8, -28.4), (4.8, -31.0), (4.2, -31.8)]
HALF_R = [(2.6, -19.4), (6.0, -20.6), (6.6, -24.4)]
SIDE_UP = [(-.6, -19.6), (-2.8, -24.0), (-2.4, -28.6), (-.4, -31.0), (1.2, -31.0)]
SIDE_FWD = [(.8, -19.4), (3.8, -21.2), (5.8, -23.6)]
TRAIN_REST = [(-5.0, -.8), (-9.0, -.3), (-13.0, .1), (-15.5, .3)]
DANCER = {
    'pose': dict(body='front', arms=[RAISED, HIP], feet=[(-1.6, 0), (1.6, 0)], hem=(-7.0, 6.8, 0), train=TRAIN_REST,
                 head='three'),
    'pose_b': dict(body='front', arms=[RAISED_B, HIP], feet=[(-1.6, 0), (1.6, 0)], hem=(-7.0, 6.8, 0),
                   train=TRAIN_REST, head='three'),
    'heel_a': dict(body='front', arms=[RAISED, HIP], feet=[(-1.8, 0), (2.4, -1)], hem=(-6.8, 7.2, -.5),
                   train=TRAIN_REST, head='three'),
    'heel_b': dict(body='front', arms=[RAISED, HIP], feet=[(-2.4, -1), (1.6, 0)], hem=(-7.3, 6.6, .5),
                   train=TRAIN_REST, head='three'),
    'heel_c': dict(body='front', arms=[RAISED_B, HIP], feet=[(-1.8, 0), (2.4, -1)], hem=(-6.8, 7.2, -.5),
                   train=TRAIN_REST, head='three'),
    'heel_d': dict(body='front', arms=[RAISED_B, HIP], feet=[(-2.4, -1), (1.6, 0)], hem=(-7.3, 6.6, .5),
                   train=TRAIN_REST, head='three'),
    'turn_a': dict(body='side', arms=[SIDE_UP, SIDE_FWD], feet=[(-.8, 0), (1.0, 0)], hem=(-7.8, 5.4, .6),
                   train=[(-4.0, -1.2), (-8.0, -2.8), (-12.5, -2.6), (-15.0, -1.2)], head='right'),
    'turn_b': dict(body='back', arms=[UP_L, UP_R], feet=[(-.8, 0), (1.0, 0)], hem=(-7.8, 7.8, 0),
                   train=[(-5.0, .2), (-6.5, 2.0), (-1.0, 2.6), (5.0, 2.3), (10.0, .8)], head='back'),
    'turn_c': dict(body='side', arms=[[(-p[0], p[1]) for p in SIDE_UP], [(-p[0], p[1]) for p in SIDE_FWD]],
                   feet=[(-.8, 0), (1.0, 0)], hem=(-5.4, 7.8, -.6),
                   train=[(4.0, -.8), (8.5, -1.8), (12.5, -1.4), (14.5, 0.0)], head='left'),
    'turn_d': dict(body='front', arms=[UP_L, UP_R], feet=[(-.8, 0), (1.2, 0)], hem=(-7.6, 7.2, 0),
                   train=[(4.0, .2), (5.5, 2.0), (-1.0, 2.5), (-7.5, 1.5), (-12.5, .5)], head='three'),
    'stamp': dict(body='front', arms=[UP_L, UP_R], feet=[(-2.0, 0), (2.2, 0)], hem=(-7.2, 7.2, 0),
                  train=TRAIN_REST, head='three'),
    'high': dict(body='front', arms=[UP_L, UP_R], feet=[(-2.0, 0), (2.2, 0)], hem=(-7.2, 7.2, 0),
                 train=TRAIN_REST, head='three'),
    'lower': dict(body='front', arms=[UP_L, HALF_R], feet=[(-1.6, 0), (1.6, 0)], hem=(-7.0, 6.8, 0),
                  train=TRAIN_REST, head='three'),
}


def arm(cv, pts, s, x, y, fig):
    """An arm: a red sleeve to the elbow with a ruffle there, then the forearm and hand in skin."""
    q = [P(x, y, s, p) for p in pts]
    skin = SKIN['dancer']
    upper = stroke(q[:2], 2.0 * s, 1.8 * s)
    fore = stroke(curve(q[1:], 4), 1.8 * s, 1.3 * s)
    cv.paint(fore, skin[0], 3, fig)
    cv.paint(upper, RED['m'], 3, fig)
    ex, ey = q[1]
    cv.paint(disc(ex, ey, 1.25 * s), RED['l'], 3, fig)
    hx_, hy_ = q[-1]
    cv.paint(disc(hx_, hy_, .9 * s), skin[0], 3, fig)


def dancer(cv, art, pose):
    L = LAY[art]
    x, y, s = L['dx'], L['dy'], L['ds']
    d = DANCER[pose]
    fig = 1
    skin = SKIN['dancer']
    # the train along the floor, drawn first: a thick curve narrowing to its tip, with a pale ruffle at its edge
    tr = curve([P(x, y, s, p) for p in d['train']], 6)
    body_t = stroke(tr, 3.4 * s, 1.4 * s)
    cv.paint(body_t, RED['m'], 3, fig)
    cv.paint(stroke(tr, 1.4 * s, .8 * s) & body_t, RED['l'], 3, fig)
    below = np.zeros_like(body_t)
    below[:-1] = body_t[1:]
    cv.paint(body_t & ~below, RED['t'], 3, fig)              # the ruffle along its lower edge
    above = np.zeros_like(body_t)
    above[1:] = body_t[:-1]
    cv.paint(body_t & ~above, RED['d'], 3, fig)
    # the skirt: fitted to the knee, then a bell of ruffled tiers to a scalloped hem
    hl, hr, tilt = d['hem']
    knee = -9.6
    side = d['body'] == 'side'
    wk = 1.6 if side else 1.9

    def half(u, h):
        """The bell's half width at u (0 at the knee, 1 at the hem), stepping out a little at each tier."""
        step = .5 * ((u > .4) + (u > .72))
        return wk + (abs(h) - wk - 1.0) * u ** 1.7 + step

    left, right = [], []
    for i in range(21):
        u = i / 20
        yy = knee + (-1.1 - knee) * u
        left.append((-half(u, hl), yy - tilt * u))
        right.append((half(u, hr), yy + tilt * u))
    bell = poly([P(x, y, s, p) for p in right + left[::-1]])
    cv.paint(bell, RED['m'], 3, fig)
    # the hem: scallops of a pale ruffle, every other pixel a row lower
    for (lx_, ly_), (rx_, ry_) in [(left[-1], right[-1])]:
        px0, py0 = P(x, y, s, (lx_, ly_))
        px1, py1 = P(x, y, s, (rx_, ry_))
        for xi in range(int(math.floor(px0 + .5)), int(math.floor(px1 + .5)) + 1):
            u = (xi + .5 - px0) / max(1e-6, px1 - px0)
            yy = int(math.floor(py0 + (py1 - py0) * u))
            cv.put(xi, yy, RED['t'], 3, fig)
            cv.put(xi, yy - 1, RED['l'], 3, fig)
    # two tiers above it: each a lit ruffle edge over the shadow of the flounce above
    for ut in (.4, .72):
        yy_ = knee + (-1.1 - knee) * ut
        w_ = half(ut + .01, hr)
        wl_ = half(ut + .01, hl)
        for xi in range(int(math.floor(x - wl_ * s + .5)), int(math.floor(x + w_ * s + .5)) + 1):
            u = (xi + .5 - x) / s
            sag = .9 * (1 - min(1, (u / max(w_, wl_)) ** 2))
            yrow = y + (yy_ + sag + tilt * ut * (1 if u > 0 else -1) * min(1, abs(u) / 4)) * s
            yi = int(math.floor(yrow))
            if bell[min(N - 1, yi), xi]:
                cv.put(xi, yi, RED['l'], 3, fig)
                cv.put(xi, yi - 1, RED['d'], 3, fig)
    # folds: two darker creases running down the lowest tier
    for fu in (-.45, .4):
        fa = P(x, y, s, (fu * 6, -2.6))
        fb = P(x, y, s, (fu * 8, -.9))
        cv.paint(bell & seg(fa[0], fa[1], fb[0], fb[1], .8), RED['d'], 3, fig)
    # the bodice: shoulders, a narrow waist, the hips
    sw = 2.0 if side else 2.9
    body = poly([P(x, y, s, p) for p in [(-sw, -19.8), (sw, -19.8), (1.3, -15.8), (2.9, -12.6), (wk, knee),
                                         (-wk, knee), (-2.9, -12.6), (-1.3, -15.8)]])
    cv.paint(body, RED['m'], 3, fig)
    # shading: the side away from the lantern darker, the near side lit
    lft = np.zeros_like(body)
    lft[:, 1:] = body[:, :-1]
    rgt = np.zeros_like(body)
    rgt[:, :-1] = body[:, 1:]
    cv.paint(body & ~lft & (CY > y - 19 * s), RED['d'], 3, fig)
    if not side:
        cv.paint(body & ~rgt & (CY > y - 19 * s), RED['l'], 3, fig)
    # neckline and neck
    nx, ny = P(x, y, s, (.2, -20.4))
    cv.paint(seg(nx, ny - .6, nx, ny + .4, 1.6 * s), skin[1], 3, fig)
    # the feet: dark heeled shoes under the hem
    for fx_, up in d['feet']:
        px, py = P(x, y, s, (fx_, up - .2))
        cv.put(int(px - .5), int(round(py)), '#2A1418', 3, fig)
        cv.put(int(px + .5), int(round(py)), '#3A2024', 3, fig)
    # arms behind come first (none here), then the head, then the arms over it
    hd = (D_HEAD_ART if art else D_HEAD)[d['head']]
    hx0 = int(round(x - 2.6 * s))
    hy0 = int(round(y - 27.2 * s))
    legend = {'h': '#1C1216', 'H': '#5A3C3A', 's': skin[0], 'z': skin[1], 'e': '#1A0C10', 'E': '#1A0C10',
              'm': '#9A4438',
              'b': '#2A1A1E', 'f': '#E83030'}
    cv.sprite(hd, {k: (v, 3) for k, v in legend.items()}, hx0, hy0, fig)
    for a in d['arms']:
        arm(cv, a, s, x, y, fig)
    return cv


GUITARIST = [       # facing our right, bent towards the guitar; the guitar is drawn over him
    '.....hhhh......',
    '....hhhhhH.....',
    '....hhhhhhH....',
    '.....hhhsss....',
    '......hzsses...',
    '.......zsss....',
    '.....WWWWzWW...',
    '....WvvWWWvvW..',
    '...WvvvWWWvvvW.',
    '...WvvvvWWvvvW.',
    '...vvvvvWvvvvv.',
    '...vvvvvvvvvvv.',
    '...vvvvvvvvvvv.',
    '...vvvvvvvvvv..',
    '...pppppppppppp',
    '...ppppppppppppp',
    '............ppp',
    '............ppp',
    '............ppp',
    '...........pp.p',
    '...........pp.p',
    '...........pp.p',
    '...........pp.p',
    '..........kkkkk',
]
STRUM = {'down': (8.4, 55.0), 'up': (9.2, 52.4)}


def guitarist(cv, art, t):
    """The guitarist on his rush chair, bent over the guitar: white shirt, dark waistcoat, the guitar's pale top
    across his lap with its neck reaching towards the dancer. His strumming hand rises and falls on the beat."""
    fig = 2
    skin = SKIN['guitar']
    x0, y0 = 0, 61 - len(GUITARIST) + 1
    wood, rush = '#6A4430', '#D8B060'
    # the chair behind him: a ladder back (two posts, two rails) and the rush seat's front edge
    for px in (x0 + 2, x0 + 13):
        cv.paint((CX > px) & (CX < px + 1) & (CY > y0 + 3) & (CY < 61.5), wood, 3, fig)
    for ry in (y0 + 5, y0 + 8):
        cv.paint((CX > x0 + 2) & (CX < x0 + 14) & (CY > ry) & (CY < ry + 1), wood, 3, fig)
    cv.paint((CX > x0 + 1) & (CX < x0 + 15) & (CY > y0 + 15.5) & (CY < y0 + 17.5), rush, 3, fig)
    cv.paint((CX > x0 + 1) & (CX < x0 + 15) & (CY > y0 + 16.5) & (CY < y0 + 17.5) & (XX.astype(int) % 2 == 0),
             '#A07C38', 3, fig)
    legend = {'h': '#1A1416', 'H': '#5A4440', 's': skin[0], 'z': skin[1], 'e': '#140A0C',
              'W': '#ECE4D4', 'v': '#34304A', 'p': '#262434', 'k': '#120C10'}
    cv.sprite(GUITARIST, {k: (v, 3) for k, v in legend.items()}, x0, y0, fig)
    # the guitar across his lap, tilted up to our right: two bouts, a waist, a pale top and a dark sound hole
    lb, ub = (x0 + 7.0, 55.0), (x0 + 11.4, 51.8)
    body = disc(*lb, 3.8, 1.1) | disc(*ub, 2.7, 1.1) | seg(lb[0], lb[1], ub[0], ub[1], 3.6)
    edge = np.zeros_like(body)
    edge[:-1, :-1] = body[1:, 1:]
    cv.paint(body, '#F2D49A', 3, fig)
    cv.paint(body & ~edge, '#9A5E2C', 3, fig)                 # the sides, where the top's edge turns away
    cv.paint(disc(x0 + 9.3, 53.4, 1.0), '#24100C', 3, fig)
    cv.paint(stroke([(ub[0] + 1.6, ub[1] - 1.6), (x0 + 18.6, 45.0)], 1.4), '#A86E3C', 3, fig)
    cv.paint(stroke([(x0 + 18.4, 45.1), (x0 + 20.2, 43.6)], 1.5), '#3A2418', 3, fig)
    # his left hand on the neck, the sleeve rolled to the elbow
    cv.paint(stroke([(x0 + 12.0, 45.2), (x0 + 14.4, 48.4)], 1.6), '#ECE4D4', 3, fig)
    cv.paint(stroke([(x0 + 14.4, 48.4), (x0 + 16.2, 47.0)], 1.3), skin[0], 3, fig)
    cv.paint(disc(x0 + 16.4, 46.6, .85), skin[2], 3, fig)
    # the strumming arm over the lower bout, the hand up or down with the beat
    strum = 'up' if 2 <= t <= 21 and t % 2 == 1 else 'down'
    hand = STRUM[strum]
    cv.paint(stroke([(x0 + 4.2, 45.6), (x0 + 3.6, 50.6)], 1.8), '#ECE4D4', 3, fig)
    cv.paint(stroke([(x0 + 3.8, 50.8), (x0 + hand[0], hand[1])], 1.4), skin[0], 3, fig)
    cv.paint(disc(x0 + hand[0] + .4, hand[1], .9), skin[2], 3, fig)
    cv.boost[cv.fig == fig] = .3


CLAPPER = {   # an older man in a dark flat cap and waistcoat, looking towards the dancer; a his hands
    'open': ['.ccc..', 'cccccc', '.sss..', '.ess..', '.zss..', 'wWWWw.', 'awwwwa', 'awwwwa', '.wwww.', 'pppppp',
             'pp..pp', '.p..p.', '.p..p.', 'kk.kk.'],
    'clap': ['.ccc..', 'cccccc', '.sss..', '.ess..', '.zss..', 'wWWWw.', 'wwaaww', 'wwwwww', '.wwww.', 'pppppp',
             'pp..pp', '.p..p.', '.p..p.', 'kk.kk.'],
}
SHAWL = {     # a woman in a green fringed shawl, her hair in a bun; f the shawl's fringe
    'open': ['.hhb..', 'hhhhb.', 'hsss..', 'hess..', '.sss..', 'gggggg', 'aggggga', 'agggga', 'ffffff', 'dddddd',
             'dd..dd', '.d..d.', '.d..d.', 'kk.kk.'],
    'clap': ['.hhb..', 'hhhhb.', 'hsss..', 'hess..', '.sss..', 'gggggg', 'ggaagg', 'gggggg', 'ffffff', 'dddddd',
             'dd..dd', '.d..d.', '.d..d.', 'kk.kk.'],
}


def clappers(cv, art, t):
    """Two people on a low bench under the orange tree, clapping the time."""
    by = FLOOR + 1
    bench = (CX > 47) & (CX < 63.5) & (CY > by - 5) & (CY < by - 3.5)
    cv.paint(bench, '#6A4430')
    cv.paint((CX > 47) & (CX < 63.5) & (CY > by - 3.5) & (CY < by - 2.5), '#3A2418')
    for lx in (48, 62):
        cv.paint((CX > lx) & (CX < lx + 1) & (CY > by - 3) & (CY < by + .5), '#3A2418')
    old = SKIN['old']
    a = 'clap' if 4 <= t <= 19 and t % 2 == 0 else 'open'
    b = 'clap' if 6 <= t <= 19 and t % 2 == 1 else 'open'
    legend = {'c': '#3A3440', 's': old[0], 'z': old[1], 'e': '#1A0C10', 'a': old[2], 'w': '#2C2834',
              'W': '#D8D0C0', 'p': '#1E1C28', 'k': '#140E12'}
    cv.sprite(CLAPPER[a], {k: (v, 3) for k, v in legend.items()}, 50, by - 14, 3)
    wo = SKIN['woman']
    legend = {'h': '#140C10', 'b': '#3A2A2C', 's': wo[0], 'e': '#0E0608', 'a': wo[2], 'g': '#2E8A62',
              'f': '#E2C26A', 'd': '#4A2236', 'k': '#140E12'}
    cv.sprite(SHAWL[b], {k: (v, 3) for k, v in legend.items()}, 57, by - 14, 4)


CAT = {      # a grey tabby sitting in profile on the wall top, facing the dancer; its tail hangs down the wall
    'sit': ['...h.h.', '...hhhh', '...hheh', '..bhhh.', '.bbbbS.', 'bsbbbS.', 'bbsbbb.', 't......', 't......',
            't......', '.t.....'],
    'flick': ['...h.h.', '...hhhh', '...hheh', '..bhhh.', '.bbbbS.', 'bsbbbS.', 'bbsbbb.', 't......', '.t.....',
              '..t....', '..t....'],
    'curl': ['...h.h.', '...hhhh', '...hheh', '..bhhh.', '.bbbbS.', 'bsbbbS.', 'bbsbbb.', 't......', 't......',
             '.t.....', '.tt....'],
}


def cat(cv, art, t):
    """A tabby on the wall top, watching; its tail flicks on the stamp."""
    cx, ctop = LAY[art]['cat']
    pose = {16: 'flick', 17: 'curl'}.get(t, 'sit')
    legend = {'h': ('#5E5868', 0), 'b': ('#4E4A5A', 0), 's': ('#2E2A38', 0), 'S': ('#7E7888', 0),
              'e': ('#E0C860', 2), 't': ('#4E4A5A', 0)}
    cv.sprite(CAT[pose], legend, cx + 2, ctop - 7, 0)


# ---- the story: the dancer's pose at each of the loop's 32 moments

STORY = [(0, 'pose'), (4, 'heel_a'), (5, 'heel_b'), (6, 'heel_c'), (7, 'heel_d'), (8, 'heel_a'), (9, 'heel_b'),
         (10, 'heel_c'), (11, 'heel_d'), (12, 'turn_a'), (13, 'turn_b'), (14, 'turn_c'), (15, 'turn_d'),
         (16, 'stamp'), (18, 'high'), (26, 'lower'), (28, 'pose'), (32, None)]


def story(t):
    for (a, p), (b, _) in zip(STORY, STORY[1:]):
        if a <= t < b:
            return p
    raise ValueError(t)


def raw_frame(k, art):
    t = tau(k)
    cv = Canvas()
    sky(cv, art)
    wall(cv, art)
    dado(cv, art)
    arch(cv, art)
    floor(cv, art)
    lantern(cv, art)
    pots(cv, art)
    fountain(cv, art, t)
    tree(cv, art, None)
    clappers(cv, art, t)
    cat(cv, art, t)
    guitarist(cv, art, t)
    dancer(cv, art, story(t))
    return light(cv, art)


def light(cv, art):
    L = np.where(cv.kind == 3, figure_light(art), lamp_light(art)) + cv.boost
    # a rim on each figure's edge that faces the lantern (to its upper right)
    f = cv.fig
    right = np.zeros_like(f)
    right[:, :-1] = f[:, 1:]
    up = np.zeros_like(f)
    up[1:] = f[:-1]
    rim = (f > 0) & ((right != f) | (up != f))
    L = L + rim * .35 * figure_light(art)
    # the corners sink into deep shadow
    vign = np.clip(1 - np.hypot((CX - 34) / 40, (CY - 44) / 34), 0, 1) ** .5
    amb = AMB * (.45 + .55 * vign)[..., None]
    out = cv.im * (amb + np.clip(L, 0, 1.15)[..., None] * WARM)
    out = np.where((cv.kind == 0)[..., None] | (cv.kind == 2)[..., None], cv.im, out)
    return np.clip(out, 0, 1)


@functools.lru_cache(maxsize=None)
def _still_face():
    return raw_frame(0, False)


def frame(k, art):
    im = raw_frame(k, art)
    if not art:                                               # nothing beside the clock may change
        still = _still_face()
        im[:28, 10:55] = still[:28, 10:55]
    return {(x, y): hx(im[y, x]) for y in range(N) for x in range(N)}


KEEP = {INK} | {stops_colour(SKY, y).upper() for y in range(28)}


@functools.lru_cache(maxsize=None)
def prepare():
    return sk.settle({art: [frame(k, art) for k in range(FRAMES)] for art in (False, True)}, KEEP)


def paint(v):
    sk.press(v, prepare()[v.art])


MOMENTS = (0, 7, 18, 19, 21, 24, 30, 40)

if __name__ == '__main__':
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, keep=KEEP, skies={'the night': SKY})
    for version in ('face', 'art'):
        sk.key_frames(SLUG, MOMENTS, version)
        sk.every_frame(SLUG, version)
    sk.panel_view(SLUG, MOMENTS)
    sk.finish(problems, code)
