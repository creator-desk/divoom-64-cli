"""school-library, "School Library": the reading nook of a school library, for the Back to School series on a 64x64 LED panel.

The picture. Three plump beanbags, mustard, teal and plum, stand on a round rug in the corner of a small school library, each with the dent of the last reader in it. A large picture book lies open in front of them. Wooden shelves
full of books stand behind, a standing lamp with a warm shade glows beside the beanbags, and one broad sunbeam falls across the nook from a high window on the left. Nobody is there; somebody's small shoes wait on the floor.

Scale. Everything stands in centimetres in front of one level camera at the height of 1.6 m. At the beanbags the face has about 25 pixels to a metre and the art version 29. A beanbag is 0.84 m wide and 0.66 m high, the rug
1.56 m across, the open book 56 by 33 cm, a shelf 36 to 38 cm from board to board, a book on it 21 to 25 cm tall, the lamp 1.26 m (face) to 1.39 m (art).

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A breath of air fills the curtain; one leaf of the book lifts with it, stands, and falls over to the right. The breath dies, the curtain hangs straight, and
the leaf, as if the reader's thumb had let it go, swings back over to where it was. Dust drifts in the beam all the while, and the lamp's glow is steady. Frame 0 shows the leaf standing.

The face. The plain plum wall over the low shelves holds the clock and the date. Nothing at x 10-54 above row 28 changes.

Helpers: Camera, Tones (ramp and step for each pixel), lay_fine, bag (a beanbag as a solid, one ray to a sample), leaf and book (sheets of paper laid in centimetres), shelf (a row of books), lamp, window, shaft (the beam)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'school-library'
FRAMES, SPEED = 48, 200
META = {"title": "School Library", "category": "everyday",
        "description": "A cosy corner of the school library: beanbags on a round rug, shelves full of books, dust in a sunbeam, and a page that turns by itself in the breeze. #backtoschool #library #pixelart"}
TEXT = ('#FFF4DC', '#FFCE7A')         # clock in cream, date in soft gold

# shadow .. full light, 11 steps (0-10); the light ends of wall, wood and rug lean to gold, so that the beam warms them
pk.register_ramps({
    'bs_lib_wall': pk.make_ramp(['#2A1434', '#4A2450', '#6C3660', '#9A5468', '#D08C6C', '#FFD890']),
    'bs_lib_wood': pk.make_ramp(['#24101E', '#4C2428', '#7C4230', '#B06C3C', '#E0A052', '#FFE09A']),
    'bs_lib_floor': pk.make_ramp(['#3A1C2C', '#6C3A38', '#A0603E', '#CC8C4C', '#F2C06A', '#FFEEB4']),
    'bs_lib_rug': pk.make_ramp(['#3A2848', '#5E4460', '#8A6676', '#B8928A', '#E8C69C', '#FFF2CC']),
    'bs_lib_mustard': pk.make_ramp(['#5A2420', '#94481C', '#CC7C1C', '#F0AC2C', '#FFD45C', '#FFF2B0']),
    'bs_lib_teal': pk.make_ramp(['#10283E', '#14505C', '#1C7E7C', '#3CAC98', '#86D4B0', '#E4F8D0']),
    'bs_lib_plum': pk.make_ramp(['#34103E', '#641E58', '#983470', '#C85888', '#F090A0', '#FFDCC8']),
    'bs_lib_paper': pk.make_ramp(['#6C4E74', '#A07E90', '#D0B0A4', '#F2DCBC', '#FFF4DC', '#FFFFF4']),
    'bs_lib_sky': pk.make_ramp(['#3C5C94', '#5C8CC0', '#84B8DC', '#B4DCE8', '#E4F2E8', '#FFFCE8']),
    'bs_lib_leaf': pk.make_ramp(['#12302C', '#1E5438', '#3C8040', '#74AC48', '#B8D86C', '#F0F8B8']),
    'bs_lib_coral': pk.make_ramp(['#4C1428', '#8C2830', '#CC4C38', '#F07C50', '#FFB080', '#FFE4C0']),
    'bs_lib_navy': pk.make_ramp(['#161A3C', '#263460', '#3C5488', '#6080AC', '#98B4CC', '#E0ECE8']),
    'bs_lib_lamp': pk.make_ramp(['#4C1E30', '#8C3C2C', '#D07830', '#FFB448', '#FFE08C', '#FFFCE0']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light is laid on afterwards along each material's own ramp and never turns grey."""

    def __init__(self):
        self.step = np.zeros((N, N))
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def box(self, x0, y0, x1, y1, name, step):
        """A rectangle, both ends included."""
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, y0, legend):
        """A hand-drawn sprite of letters, its top left at (x0, y0); legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lift(self, by):
        self.step = np.clip(self.step + by, 0, 10)

    def lay(self, im):
        """Colour it over im, tones in quarter steps."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, np.round(self.step * 4) / 4)[on]


# ---- shapes on a finer grid

S = 6                                 # samples to a pixel, across and down
FY, FX = (np.mgrid[0:N * S, 0:N * S] + 0.5) / S


def poly(pts):
    """The samples inside a polygon of (column, row) corners, pixel (0, 0) covering 0..1."""
    on = np.zeros(FX.shape, bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > FY) != (yj > FY)) & (FX < (xj - xi) * (FY - yi) / (yj - yi) + xi)
        j = i
    return on


def cells(a):
    """A fine array as (N, N, S * S): the samples of each pixel."""
    return a.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)


def lay_fine(T, masks, full=0.5):
    """Lay shapes given on the fine grid, [(mask, ramp, step), ...], later ones on top. Each pixel goes whole to the material that covers most of it, or stays as it was if together they cover less than `full`."""
    lab = np.zeros((N * S, N * S), int)
    for i, (on, _, _) in enumerate(masks):
        lab[on] = i + 1
    c = cells(lab)
    share = np.stack([(c == i + 1).sum(-1) for i in range(len(masks))])
    best, on = share.argmax(0), share.sum(0) >= full * S * S
    for i, (_, ramp, step) in enumerate(masks):
        T.put(on & (best == i), ramp, step)


# ---- the room, in centimetres: x to the right of the middle, y away from us, z up from the floor

EYE = 160.0


class Camera:
    """A level camera 1.6 m up with a shifted lens, so that upright things stay upright. row: the horizon's row; f: pixels times centimetres."""

    def __init__(self, row, f):
        self.row, self.f = row, f

    def at(self, x, y, z=0.0):
        """(column, row) of a point."""
        s = self.f / y
        return N / 2 + x * s, self.row + (EYE - z) * s

    def floor(self):
        """Where each sample's ray meets the floor: (x, y)."""
        y = self.f * EYE / np.maximum(FY - self.row, 0.5)
        return (FX - N / 2) * y / self.f, y


# ---- the beanbags

SUN = np.array([-0.62, 0.10, 0.78])
SUN = SUN / np.linalg.norm(SUN)


def _ell(p, c, r):
    q = [(p[i] - c[i]) / r[i] for i in range(3)]
    k = np.sqrt(q[0] ** 2 + q[1] ** 2 + q[2] ** 2) + 1e-9
    return (k - 1) * min(r) * (0.5 + 0.5 * k / (k + 0.3))


def _join(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def _sack(x, y, z, look):
    """Roughly the distance to a beanbag's skin: a broad slumped foot, a fuller back, and the dent of a sitter pressed into the front of the top."""
    p = (x * look.get('flip', 1) - look.get('lean', 0.0) * z, y, z)
    body = _join(_ell(p, (0, -1, 13), (42, 39, 23)), _ell(p, (0, 13, 36), look.get('back', (29, 21, 26))), 15)
    seat = _ell(p, look.get('dent', (0, -13, 56)), look.get('seat', (23, 25, 23)))
    body = -_join(-body, seat, 7)
    turn = np.arctan2(p[0], -(y - 14))
    for a, d in look.get('folds', ()):                                          # soft furrows running down from the tuft
        body = body + d * np.exp(-((turn - a) / 0.13) ** 2) * np.clip((62 - z) / 30, 0, 1) * np.clip(z / 14, 0, 1)
    return np.maximum(np.minimum(body, _ell(p, (0, 16, 62), (5.0, 4.5, 3.5))), -z)


def bag(T, cam, x, y, ramp, look, base=4.4):
    """A beanbag standing at (x, y): one ray to a sample, toned by how its skin faces the sun and the lamp. Returns the pixels it covers."""
    s = cam.f / y
    c0, r0 = cam.at(x, y)
    on = (np.abs(FX - c0) < 56 * s) & (FY < r0 + 40 * s) & (FY > r0 - 80 * s)
    u, v = (FX[on] - N / 2) / cam.f, (FY[on] - cam.row) / cam.f                 # the ray: (u, 1, -v) for a centimetre ahead
    ca, sa = math.cos(look.get('turn', 0.0)), math.sin(look.get('turn', 0.0))

    def skin(t, dx=0.0, dy=0.0, dz=0.0):
        px, py = u * t - x + dx, t - y + dy
        return _sack(px * ca + py * sa, -px * sa + py * ca, EYE - v * t + dz, look)
    t = np.full(u.shape, y - 75.0)
    ln = np.sqrt(1 + u * u + v * v)
    for _ in range(90):
        t = t + np.clip(skin(t), -2, 12) * 0.7 / ln
    hit = (np.abs(skin(t)) < 0.8) & (t < y + 70)
    e = 1.2
    n = np.stack([skin(t, dx=e) - skin(t, dx=-e), skin(t, dy=e) - skin(t, dy=-e), skin(t, dz=e) - skin(t, dz=-e)])
    n = n / (np.sqrt((n ** 2).sum(0)) + 1e-9)
    z = EYE - v * t
    sun = np.clip((n * SUN[:, None]).sum(0), -0.4, 1)
    lamp = np.clip(n[0] * 0.80 + n[2] * 0.45 + n[1] * 0.1, 0, 1)
    tone = base - 2.1 + 4.2 * sun + 0.9 * lamp * look.get('lamp', 0.5) - 1.5 * np.clip((9 - z) / 9, 0, 1)
    val, cov = np.zeros(FX.shape), np.zeros(FX.shape)
    val[on], cov[on] = np.where(hit, tone, 0), hit
    share = cells(cov).mean(-1)
    step = cells(val).sum(-1) / np.maximum(cells(cov).sum(-1), 1)
    m = share >= 0.5
    T.put(m, ramp, np.round(step * 1.25) / 1.25)
    return m


# ---- the book

PAGE, TALL = 28.0, 33.0               # a page's width and height


def blue_page(a, b):
    """A picture on a left page: sky, a green hill and a cream margin. a: 0 at the fold .. 1 at the outer edge; b: 0 at the foot .. 1 at the top."""
    edge = (a < 0.12) | (a > 0.90) | (b < 0.12) | (b > 0.90)
    hill = b < 0.34 + 0.24 * np.sin(a * 2.6)
    return np.where(edge, 0, np.where(hill, 1, 2))


def bars_page(a, b):
    """A right page: cream with a round coral shape over two soft bars."""
    shape = np.hypot((a - 0.52) / 0.26, (b - 0.64) / 0.22) < 1
    bars = (a > 0.2) & (a < 0.82) & ((np.abs(b - 0.20) < 0.06))
    return np.where(shape, 3, np.where(bars, 4, 0))


def warm_page(a, b):
    """The other side of the leaf: a broad gold picture with a teal shape."""
    edge = (a < 0.12) | (a > 0.90) | (b < 0.12) | (b > 0.90)
    low = b < 0.40 - 0.16 * a
    return np.where(edge, 0, np.where(low, 6, 5))


INK = {0: ('bs_lib_paper', 7.4), 1: ('bs_lib_leaf', 5.6), 2: ('bs_lib_sky', 5.0), 3: ('bs_lib_coral', 5.4), 4: ('bs_lib_paper', 4.0), 5: ('bs_lib_mustard', 6.2), 6: ('bs_lib_plum', 5.0), 7: ('bs_lib_coral', 3.2), 8: ('bs_lib_paper', 4.6)}


class Sheets:
    """Sheets of paper in centimetres, splatted into a fine depth buffer and then given to pixels whole."""

    def __init__(self, cam, x, y, turn):
        self.cam, self.x, self.y = cam, x, y
        self.c, self.s = math.cos(turn), math.sin(turn)
        self.deep = np.full(FX.shape, 1e9)
        self.ink = np.full(FX.shape, -1)
        self.tone = np.zeros(FX.shape)

    def lay(self, u, v, z, ink, tone):
        """Points: u across the book, v up its pages, z above the floor, all in centimetres."""
        x, y = self.x + u * self.c - v * self.s, self.y + u * self.s + v * self.c
        col, row = self.cam.at(x, y, z)
        i, j = np.floor(col * S).astype(int).ravel(), np.floor(row * S).astype(int).ravel()
        d = (y - 0.75 * z).ravel()                                              # nearer the eye: toward us or higher
        ink, tone = np.broadcast_to(ink, u.shape).ravel(), np.broadcast_to(tone, u.shape).ravel()
        ok = (i >= 0) & (i < N * S) & (j >= 0) & (j < N * S)
        order = np.argsort(-d[ok], kind='stable')
        i, j, d, ink, tone = (a[ok][order] for a in (i, j, d, ink, tone))
        near = d < self.deep[j, i]
        i, j, d, ink, tone = (a[near] for a in (i, j, d, ink, tone))
        self.deep[j, i], self.ink[j, i], self.tone[j, i] = d, ink, tone

    def give(self, T, full=0.5):
        ink, tone = cells(self.ink), cells(self.tone)
        share = np.stack([(ink == i).sum(-1) for i in range(9)])
        best, on = share.argmax(0), share.sum(0) >= full * S * S
        for i, (ramp, step) in INK.items():
            m = on & (best == i)
            t = np.where(ink == i, tone, 0).sum(-1) / np.maximum((ink == i).sum(-1), 1)
            T.put(m, ramp, step + np.round(t * 2) / 2)
        return on


GA, GB = np.meshgrid(np.linspace(0, 1, 190), np.linspace(0, 1, 190))


def leaf_curve(angle, curl):
    """A leaf's cross-section: points (u, z) and the slope along it, from the fold to its free edge. angle: 0 flat on the right .. 180 flat on the left; curl: degrees by which the free edge trails behind."""
    a = np.linspace(0, 1, 190)
    th = np.radians(np.clip(angle + curl * a, 0, 180))
    # flat on either side it follows the swell of the pages under it
    du = np.cos(th) * PAGE / 189
    dz = np.sin(th) * PAGE / 189
    return np.concatenate([[0], np.cumsum(du)[:-1]]), np.concatenate([[0], np.cumsum(dz)[:-1]]), th


def swell_of(u):
    """The height of the open pages: they rise from the fold and sink to the outer edge."""
    a = np.abs(u) / PAGE
    return 1.4 + 2.6 * np.sin(np.clip(a, 0, 1) ** 0.55 * math.pi) ** 0.8


def book(T, cam, x, y, turn, angle, curl):
    """The open picture book: a coral cover, its two pages, and one leaf at `angle`. Returns its pixels."""
    B = Sheets(cam, x, y, turn)
    v = (GB - 0.5) * TALL
    for side in (-1, 1):
        B.lay(side * GA * (PAGE + 1.4), (GB - 0.5) * (TALL + 2.6), 0 * GA + 0.4, 7, 0.0)
        u = side * GA * PAGE
        z = swell_of(u)
        B.lay(u, 0 * u - TALL / 2, z * GB, 8, 0.0)                              # the block of pages, seen from its near side
        fold = -2.2 * np.exp(-(GA / 0.07) ** 2)
        slope = (0.5 if side < 0 else -0.2)
        B.lay(u, v, z, (blue_page if side < 0 else bars_page)(GA, GB), fold + slope)
    if angle < 179 or curl:
        cu, cz, th = leaf_curve(angle, curl)
        z = np.maximum(cz + 1.6, swell_of(cu) + 0.5)
        u, z = np.broadcast_to(cu, GA.shape), np.broadcast_to(z, GA.shape)
        back = np.sin(th) * (-x * math.cos(turn) - y * math.sin(turn)) - np.cos(th) * EYE < 0    # which side of it we see, along its curve
        face = np.degrees(th)
        lit = np.where(face > 90, 1.0, -0.6 + 0.6 * np.cos(np.radians(face)))
        ink = np.where(back, warm_page(GA, GB), blue_page(GA, GB))
        B.lay(u, v, z, ink, np.broadcast_to(lit, GA.shape))
    else:
        B.lay(-GA * PAGE, v, swell_of(GA * PAGE) + 0.5, blue_page(GA, GB), 0.5 - 2.2 * np.exp(-(GA / 0.07) ** 2))
    return B.give(T)


# ---- shelves, lamp, window

BOOKS = dict(r=('bs_lib_coral', 2.6), R=('bs_lib_coral', 4.6), o=('bs_lib_mustard', 2.8), O=('bs_lib_mustard', 4.8), t=('bs_lib_teal', 2.4), T=('bs_lib_teal', 4.4), n=('bs_lib_navy', 2.6), N=('bs_lib_navy', 4.2),
             p=('bs_lib_plum', 2.2), P=('bs_lib_plum', 4.0), g=('bs_lib_leaf', 2.8), G=('bs_lib_leaf', 4.4), c=('bs_lib_paper', 3.0), C=('bs_lib_paper', 4.6), b=('bs_lib_wood', 4.4))


def shelf(T, x0, foot, row, dim=0.0):
    """Books on a board. row: words set from x0 to the right; foot: the lowest row of the books. A word is a colour, a width and a height ('r26'); a '/' after it makes it lean left on its neighbour; '_3' is a gap of 3; '=5rnt' is
    a pile of books 5 wide lying flat, from below."""
    x = x0
    for w in row.split():
        if w[0] == '_':
            x += int(w[1:])
        elif w[0] == '=':
            wide = int(w[1])
            for j, c in enumerate(w[2:]):
                ramp, step = BOOKS[c]
                short = j % 2
                T.box(x + short, foot - j, x + wide - 1 - (j > 1), foot - j, ramp, step + 0.6 + dim)
            x += wide
        else:
            ramp, step = BOOKS[w[0]]
            wide, high = int(w[1]), int(w[2])
            lean = w.endswith('/')
            for j in range(high):
                off = -(j * 2 // high) if lean else 0
                for i in range(wide):
                    tone = step + dim + (0.7 if i == 0 and wide > 1 else 0.0) - (0.8 if i == wide - 1 and wide > 2 else 0.0) + (0.5 if j == high - 1 else 0)
                    T.dot(x + i + off, foot - j, ramp, tone)
            x += wide


def case(T, x0, x1, boards, top, rows, dim=0.0, ends=(True, True)):
    """A bookcase seen from the front: its dark back, one level board under each row of books and its end panels."""
    T.box(x0, top, x1, boards[-1], 'bs_lib_wood', 1.2 + dim)
    for b, r in zip(boards, rows):
        if r:
            shelf(T, x0 + (1 if ends[0] else 0), b - 1, r, dim)
    for b in boards:
        T.box(x0, b, x1, b, 'bs_lib_wood', 4.6 + dim)
    if ends[0]:
        T.box(x0, top, x0, boards[-1], 'bs_lib_wood', 5.4 + dim)
    if ends[1]:
        T.box(x1, top, x1, boards[-1], 'bs_lib_wood', 3.4 + dim)


def lamp(T, cam, x, y, high, wide):
    """A standing lamp: a round foot, a thin brass stem and a warm cloth shade, brightest low in its middle."""
    s = cam.f / y
    c, foot = cam.at(x, y)
    c = math.floor(c)
    top = int(round(foot - high * s))
    deep = int(round(wide * 0.70 * s))
    T.box(c, top + deep, c, int(foot), 'bs_lib_lamp', 1.0)
    T.put(np.hypot((XX - c) / 4.2, (YY - foot) / 1.6) < 1, 'bs_lib_lamp', 1.2)
    for j in range(deep):
        h = int(round((0.21 + 0.28 * j / max(deep - 1, 1)) * wide * s))
        for i in range(-h, h + 1):
            a = abs(i) / (h + 0.5)
            T.dot(c + i, top + j, 'bs_lib_lamp', 8.4 - 2.6 * a ** 2 - 0.9 * abs(j / deep - 0.62) * 2 - (0.6 if i > 0 else 0) - (1.4 if j == deep - 1 else 0))
    return c, top + deep * 0.6


def window(T, x0, y0, x1, y1, blow, art):
    """The high window: a pale frame, sky with a tree outside, and a linen curtain at its right that the air fills. blow: 0 hanging .. 1 full."""
    T.box(x0, y0, x1, y1, 'bs_lib_paper', 6.0)
    T.box(x0 + 1, y0 + 1, x1 - 1, y1 - 2, 'bs_lib_sky', 8.4)
    for cx, cy, q in ((x0 + 1, y1 - 2, 4.4), (x0 + 6, y1, 4.6), (x1 - 3, y1 - 1, 5.2)):        # a tree outside, in three soft clumps
        m = np.hypot(XX - cx, YY - cy) < q
        m &= (XX > x0) & (XX < x1) & (YY < y1 - 1) & (YY > y0)
        T.put(m, 'bs_lib_leaf', 6.6)
        T.put(m & (np.hypot(XX - cx + 1.2, YY - cy + 1.4) < q - 1.2), 'bs_lib_leaf', 7.8)
    T.box(x0 - 1, y1, x1 + 1, y1, 'bs_lib_wood', 7.0)
    curtain(T, x1, y0, y1 + (3 if art else 2), blow, 3 if art else 2)


def curtain(T, x, y0, y1, blow, wide):
    """A linen curtain drawn back to the window's right side; the air from the window swells its lower half out over the wall."""
    for y in range(max(y0, 0), y1 + 1):
        h = (y - y0) / (y1 - y0)
        out = blow * (2.6 if wide > 2 else 1.4) * math.sin(math.pi * min(h, 1) ** 1.5 * 0.80)
        a, b = int(round(x - wide + 1 + out * 0.5)), int(round(x + 1 + out))
        for i in range(a, b + 1):
            T.dot(i, y, 'bs_lib_coral', 4.6 - 1.8 * ((i - a) % 2) + 0.6 * (i == a))


def shaft(cam, P):
    """How much light the beam adds at each pixel: 0..1, wider toward us, with edges in soft steps."""
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = P['beam']                          # upper edge from a to b, lower edge from d to c
    cx1 = FX + 0.0
    up = (bx - ax) * (FY - ay) - (by - ay) * (cx1 - ax)
    up = up / math.hypot(bx - ax, by - ay)                                      # pixels below the upper edge
    lo = (cx - dx) * (FY - dy) - (cy - dy) * (cx1 - dx)
    lo = -lo / math.hypot(cx - dx, cy - dy)
    a = np.clip(np.minimum(up / 2.2, lo / 2.2), 0, 1)
    return np.round(cells(a).mean(-1) * 4) / 4


# a plant in a pot, a wooden boat and a child's shoe
PLANT = ['.G.g.', 'gGGgG', '.GgGg', 'g.G.g', '.OOO.', '.OOo.']
BOAT = ['..C..', '..CC.', '..CCC', '..w..', 'RRRRR', '.rrr.']
THING_INK = dict(G=('bs_lib_leaf', 6.0), g=('bs_lib_leaf', 4.2), O=('bs_lib_coral', 5.0), o=('bs_lib_coral', 3.6), C=('bs_lib_paper', 7.0), w=('bs_lib_paper', 3.6), R=('bs_lib_mustard', 5.6), r=('bs_lib_mustard', 3.8))
SHOE = ['Rr...', 'RRCR.', 'rRRRR', 'CCCCC']
SHOE_INK = dict(R=('bs_lib_navy', 5.6), r=('bs_lib_navy', 3.6), C=('bs_lib_paper', 7.4))

# ---- the two pictures

PLAN = {
    False: dict(cam=Camera(8.0, 66.0), wall=300.0,
                bags=[(2, 285, 'bs_lib_plum', dict(turn=-0.85, dent=(0, -16, 54), folds=((-0.5, 2.0), (1.0, 2.0)), lamp=0.5)),
                      (-76, 247, 'bs_lib_mustard', dict(turn=-0.62, dent=(0, -14, 55), folds=((-0.5, 2.4), (0.9, 2.2)), lamp=0.3)),
                      (72, 250, 'bs_lib_teal', dict(turn=-1.0, dent=(0, -18, 53), folds=((-0.5, 2.2), (0.9, 2.2)), lamp=0.9))],
                rug=(0, 277, 78), lamp=(112, 285, 126, 42), book=(-1, 233, -0.5), air=8, beam=((6, 14), (50, 63), (17, 63), (3, 27)), shoes=(49, 58)),
    True: dict(cam=Camera(2.0, 75.0), wall=318.0,
               bags=[(6, 292, 'bs_lib_plum', dict(turn=-0.85, dent=(0, -16, 54), folds=((-0.5, 2.0), (1.0, 2.0)), lamp=0.5)),
                     (-67, 250, 'bs_lib_mustard', dict(turn=-0.62, dent=(0, -14, 55), folds=((-0.5, 2.4), (0.9, 2.2)), lamp=0.3)),
                     (70, 252, 'bs_lib_teal', dict(turn=-1.0, dent=(0, -18, 53), folds=((-0.5, 2.2), (0.9, 2.2)), lamp=0.9))],
               rug=(0, 277, 78), lamp=(98, 296, 139, 46), book=(-1, 236, -0.5), air=0, beam=((18, 0), (56, 60), (20, 63), (4, 14)), shoes=(50, 58)),
}


def story(p):
    """The pose p: (the leaf's angle, its curl, how full the curtain is)."""
    angle = float(np.interp(p, [0, 1, 2, 3, 4, 5, 13, 14, 15, 16, 17, 18, 19, 20, 21, 27, 28, 29, 30, 31, 32], [98, 70, 38, 12, 3, 0, 0, 12, 30, 52, 100, 118, 140, 164, 180, 180, 168, 152, 136, 118, 98]))
    curl = float(np.interp(p, [0, 1, 2, 3, 4, 5, 13, 14, 16, 17, 18, 20, 21, 27, 29, 32], [34, 60, 72, 46, 30, 0, 0, -8, -46, -62, -44, -22, 0, 0, 24, 34]))
    blow = float(np.interp(p, [0, 4, 9, 16, 24, 27, 32], [0.85, 1.0, 0.8, 0.1, 0.0, 0.2, 0.85]))
    return angle, curl, blow


LOW = ['r26 n25 c15 _1 p26 o25 t26 t26 g15 =5rnc _1 n26 b25 p26/ _2 R26 o16 c25 t25 g26 _2 n15 p26 r25 o25 =6tbr _2 n26',
       'b26 t25 p25 r16 _1 =6nop _1 c25 g26 n26 r25 o15 p26/ _3 t26 b25 O25 n26 r15 _2 c25 p25 g26 t26 r26 n25']
TALLR = ['n25 r26 o15 t26 _1 p25', 'n26 _7 c25', 't26 b25 =5rnc _1 g26', 'o25 n26 r25 _1 t26 p25', 'r26 g25 b26 n15 c25', 'n26 p25 t26 o25 r25']
ARTR = ['n26 r25 c15 t26 o25 _1 p26 g25 =6rnb _1 n26 t25 p26/ _2 r26 b25 o26 n25', 'p26 o25 t26 r26 _6 n26 c25 b26 g15 p25 R26 t26 n25 r26/ _2 o25 p26', 't25 n26 b25 _1 r26/ _2 c25 O26 p25 g26 n26 _1 =6tpr _1 t26 r25 n26',
        'r26 =6nob _1 t26 p25 n26 g25 _6 r26 b26 _1 p26 t25 o26 n26 r25', 'n25 p26 r26 t25 o26 _1 b26 n26 g25 r25 p26 c25 t26 n26 r25 o25']


def scene(art, p=0, only=None):
    P = PLAN[art]
    cam = P['cam']
    angle, curl, blow = story(p)
    T = Tones()
    T.put(np.ones((N, N), bool), 'bs_lib_wall', 3.4 if not art else 3.2)
    foot = int(round(cam.at(0, P['wall'])[1]))
    # the floor: boards running away from us
    fx, fy = cam.floor()
    on = FY >= foot
    seam = np.abs((fx / 17.0) % 1 - 0.5) > 0.46
    plank = np.floor(fx / 17.0)
    tone = 3.6 + 0.35 * (np.sin(plank * 2.4) > 0) - 0.25 * (np.sin(plank * 5.1) > 0.3)
    T.put(cells(on).mean(-1) > 0.5, 'bs_lib_floor', cells(tone).mean(-1))
    T.put(cells(on & seam).mean(-1) > 0.5, 'bs_lib_floor', 2.8)
    if art:
        window(T, 2, -2, 18, 15, blow, art)
        case(T, 0, 21, [30, 39], 22, LOW, -0.3, (False, True))
        T.box(0, 21, 22, 21, 'bs_lib_wood', 5.6)
        case(T, 24, 63, [3, 12, 21, 30, 39], 0, ARTR, -0.3, (True, False))
        T.sprite(PLANT, 34, 6, THING_INK)
        T.sprite(BOAT, 42, 24, THING_INK)
    else:
        window(T, -1, 1, 7, 20, blow, art)
        case(T, 0, 52, [34, 42], 27, LOW, -0.3, (False, False))
        T.box(0, 26, 52, 26, 'bs_lib_wood', 5.6)
        case(T, 53, 63, [2, 10, 18, 26, 34, 42], 0, TALLR, -0.3, (True, False))
        T.sprite(PLANT, 56, 4, THING_INK)
    # the rug
    rx, ry, rr = P['rug']
    d = np.hypot(fx - rx, fy - ry) / rr
    lay_fine(T, [(d < 1, 'bs_lib_rug', 4.6), (d < 0.95, 'bs_lib_wall', 2.6), (d < 0.89, 'bs_lib_rug', 3.6)])
    # soft shadows of the bags, to the right and toward us
    for x, y, _, _ in P['bags']:
        sh = np.hypot((fx - x - 10) / 48, (fy - y + 8) / 42) < 1
        T.step[(cells(sh).mean(-1) >= 0.5) & (YY >= foot)] -= 1.5
    beam = shaft(cam, P)
    lx, ly = lamp(T, cam, *P['lamp'])
    glow = np.clip(1 - np.hypot((XX - lx) / 13, (YY - ly) / 12), 0, 1)
    shade = T.name == T.index('bs_lib_lamp')
    T.lift(np.where(shade, 0, np.round(glow * 2.2 * 2) / 2 * (1 if art else np.where((XX < 53) & (YY < 26), 0, 1))))
    T.lift(np.where(shade, 0, beam * np.where(YY >= foot, 2.9, 2.8) * np.where((YY < 21) & (XX < (19 if art else 10)), 0.3, 1)))
    for x, y, ramp, look in P['bags']:
        m = bag(T, cam, x, y, ramp, look)
        T.lift(np.where(m, beam * 0.7, 0))
    T.sprite(SHOE, *P['shoes'], SHOE_INK)
    T.sprite(SHOE, P['shoes'][0] + 6, P['shoes'][1] + 1, SHOE_INK)
    m = book(T, cam, *P['book'], angle, curl)
    T.lift(np.where(m, 0.8, 0))
    T.book = m
    return T


def picture(art, k):
    im = np.zeros((N, N, 3))
    T = scene(art, beat(k))
    T.lay(im)
    b = shaft(PLAN[art]['cam'], PLAN[art])
    soft = np.where(np.isin(T.name, [T.index(n) for n in ('bs_lib_mustard', 'bs_lib_teal', 'bs_lib_plum')]) & (YY > 24), 0.5, 1.0)
    air = (0.22 * b * soft * np.where((YY < 15) & (XX < 19), 0.4, 1) * (T.name != T.index('bs_lib_paper')) * (XX >= PLAN[art]['air']))[..., None]       # the lit dust of the beam itself
    im = im * (1 - air) + np.array([255.0, 200.0, 104.0]) * air
    for x, y, a in motes(art, beat(k)):
        if b[y, x] >= 0.75 and not T.book[y, x]:
            im[y, x] = im[y, x] * (1 - a) + np.array([255.0, 240.0, 190.0]) * a
    return im


# dust in the beam: (column, row, the pose it starts to show, its drift in pixels a step to the right and down)
MOTES = {
    False: [(17, 31, 2, 1, 0), (22, 39, 12, 0, 1), (26, 46, 22, 1, 1), (33, 47, 6, -1, 0), (24, 57, 27, 1, 0), (41, 60, 14, 0, -1), (30, 60, 19, 1, 0), (20, 34, 24, 0, 1)],
    True: [(10, 18, 3, 1, 0), (17, 22, 14, 0, 1), (22, 18, 25, 1, 1), (27, 27, 8, 0, 1), (24, 35, 19, 1, 0), (33, 33, 29, 0, -1), (36, 41, 11, 1, 0), (27, 45, 23, 0, 1), (22, 59, 6, 1, 0), (46, 58, 17, 0, -1), (13, 27, 30, 1, 0)],
}


def motes(art, p):
    """The motes of a pose: (column, row, strength). Each shows for 16 poses, moves a pixel every four and swells and fades once."""
    for x, y, start, dx, dy in MOTES[art]:
        q = (p - start) % BEATS
        if q < 16:
            yield x + dx * (q // 4), y + dy * (q // 4), 0.85 * math.sin(math.pi * (q + 0.5) / 16)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(picture(art, next(k for k in range(FRAMES) if beat(k) == p)), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'nook')


if __name__ == '__main__':
    wall = pk.shade('bs_lib_wall', 3.4)
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'wall': [(0, wall), (63, wall)]})
    pk.finish(problems, code)
