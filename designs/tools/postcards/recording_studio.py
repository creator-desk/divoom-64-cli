"""recording-studio: Take One, a night design of the Tennessee series.

The picture. A small recording studio at night, its walls of honey-brown boards. A big microphone of our own shape leans
on its stand in front: a wide head of silver mesh in a bright frame, a brass collar and a tapering teal body, with warm
lamplight down one edge. Behind it on the right stands a tape machine, seen at an angle, its front lit amber: a large
full reel high on the left, a small, nearly empty one lower on the right, and three columns of small level lights.
Guitars of unlike shape and colour hang tilted on the boards, and a shaded lamp hangs at the top left.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The lamp warms a little and the reels begin to turn; the tape slides
from the full reel to the empty one while the level lights rise and fall with two phrases; the reels slow and stop. Then
they wind back, the lamp settles, and all is ready for the next take. Frame 0: all at rest.

The face. The same room drawn again lower down, under plain dark boards, a guitar and the lamp in the side columns;
nothing at x 10-54 above row 28 moves.

The ramps tn_timber and tn_lamp, the text pair for dark scenes and the helpers vn, ease, colours, whole, beat and Tones
come from the series' opener (smokies_wildflowers.py); tn_studio_* belong to this design.

Helpers to copy:
- local (a tilted frame of its own for a solid) and cover (which pixels a shape fills, from 36 samples each);
- guitar (two bodies), microphone, reel (a three-lobed reel at any angle, averaged so that it turns smoothly).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'recording-studio'
FRAMES, SPEED = 48, 200
META = {"title": "Take One", "category": "creative",
        "description": "A small recording studio at night: a big microphone waits in the lamplight, guitars hang on the "
                       "wall and the reels of a tape machine turn. #tennessee #music #pixelart"}
# the series' pair for dusk, night, indoor and cave scenes, light on dark: a lamp-cream clock and a peach date
TEXT_DARK = ('#FFEFC4', '#FFBE88')

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # old timber, bark, wooden rooms, horses: plum-brown (0-2), chestnut (3-5), honey (6-7), sunlit (8-10)
    'tn_timber': pk.make_ramp(['#2C1A38', '#5A3038', '#8E5638', '#BE8448', '#E2B470', '#FAE2AC']),
    # lamps, windows, bulbs: plum and rust (0-3), orange (4-5), amber (6-7), gold to cream bulb (8-10)
    'tn_lamp': pk.make_ramp(['#3E1A48', '#8A3040', '#D4602C', '#F89C34', '#FFCE6C', '#FFF2C6']),
    # sunset and night sky: indigo (0-2), violet (3-4), rose (5-6), peach to gold (7-10)
    'tn_dusk': pk.make_ramp(['#1C1C52', '#3C3284', '#7448A0', '#BE5E9C', '#F08478', '#FFB868', '#FFE2A0']),
    # steel mesh and reels: night blue (0-2), steel (3-5), silver (6-8), lamplit cream (9-10)
    'tn_studio_steel': pk.make_ramp(['#1E1C48', '#3E4878', '#6C84AC', '#A4BCD0', '#DCE4DC', '#FFF6D8']),
    # teal enamel: deep (0-2), teal (3-5), bright edge (6-8), lamplit (9-10)
    'tn_studio_teal': pk.make_ramp(['#141C44', '#16465E', '#1E7C80', '#48AE9C', '#A0DCB0', '#FFF0C0']),
    # the machine's lit front: plum (0-2), bronze (3-4), amber (5-7), pale gold (8-10)
    'tn_studio_front': pk.make_ramp(['#3A1C44', '#7A3C3C', '#B86C38', '#E8A044', '#FFCC74', '#FFEEBC']),
    # red lacquer: wine (0-2), red (3-5), coral (6-8)
    'tn_studio_red': pk.make_ramp(['#3A1040', '#7E1C42', '#C23440', '#F06048', '#FF9C70', '#FFDCAC']),
    # level lights, low to high: unlit plum (0), green (1-4), lime (5-6), amber (7-10)
    'tn_studio_level': pk.make_ramp(['#4C3048', '#58B878', '#78DC84', '#C8E070', '#FFC850', '#FFA83C']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)
S = 6                                 # sub-samples a pixel each way
SY, SX = np.mgrid[0:N * S, 0:N * S].astype(float)
SY, SX = (SY + 0.5) / S - 0.5, (SX + 0.5) / S - 0.5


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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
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

    def shade(self, on, by):
        """Darken what is already painted under the mask `on` by so many steps."""
        self.step[on] = np.maximum(0.4, self.step[on] - by)

    def lay(self, im, lift=None):
        """Colour it over im. lift: steps added per pixel."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step if lift is None else self.step + lift
            im[on] = colours(name, whole(s, 4))[on]


def local(a, b):
    """The frame of a solid standing on `a` with its top toward `b`: f(x, y) gives (along from a, across to the right),
    in pixels."""
    d = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    return lambda x, y: ((x - a[0]) * ux + (y - a[1]) * uy, -(x - a[0]) * uy + (y - a[1]) * ux)


def cover(inside, need=0.5):
    """The pixels of which a shape fills at least `need`. inside(x, y): the shape, on arrays."""
    return inside(SX, SY).reshape(N, S, N, S).mean((1, 3)) >= need


def trim(on):
    """A solid's mask without the single pixels that stick out of its edge."""
    p = np.pad(on, 1).astype(int)
    return on & (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:] >= 2)


# ---- the room

def wall(T, P):
    """Upright boards of unlike width, honey brown, plain and dark behind the clock."""
    s = np.zeros((N, N))
    for i, (a, b) in enumerate(zip(P['seams'], P['seams'][1:])):
        on = (XX >= a) & (XX < b)
        grain = vn(XX * 1.0, YY * 0.16, 1.5, 11 + i)
        s = np.where(on, P['wall'] + 0.5 * (_hash(i, 3, 5) - 0.5) + P['grain'] * (grain - 0.5), s)
        s = np.where(on & (XX == a), s - P['seam'], s)
    T.put(YY < N, 'tn_timber', whole(s, 2))


def floor(T, P):
    """A skirting board, a few floorboards and a plum-red rug in front."""
    y = P['floor']
    T.put(YY >= y, 'tn_timber', whole(1.6 + 0.5 * ((YY - y) % 3 == 0), 2))
    T.put((YY >= y - 2) & (YY < y), 'tn_timber', np.where(YY < y - 1, 4.4, 1.0))
    rug = YY >= y + 2 + 0.06 * XX
    T.put(rug, 'tn_studio_red', np.where(YY < y + 3 + 0.06 * XX, 3.6, 2.2))


def guitar(T, kind, a, b, w, behind=True):
    """A guitar hanging on the wall: foot of the body a, head b, w: half the width of the lower bout."""
    f = local(a, b)
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    up, low = {'round': (0.76, 1.0), 'horn': (0.86, 0.96)}[kind]

    def body(x, y):
        u, v = f(x, y)
        lower = ((u - 0.86 * w) / (0.92 * w)) ** 2 + (v / (low * w)) ** 2 <= 1
        upper = ((u - 1.98 * w) / (0.74 * w)) ** 2 + (v / (up * w)) ** 2 <= 1
        waist = (u > 0.8 * w) & (u < 2 * w) & (np.abs(v) < 0.62 * w)
        shape = lower | upper | waist
        if kind == 'horn':                              # one long horn, one short, and a bite at the neck on one side
            horn = ((u - 2.55 * w) / (0.75 * w)) ** 2 + ((v + 0.60 * w) / (0.30 * w)) ** 2 <= 1
            bite = ((u - 2.75 * w) / (0.62 * w)) ** 2 + ((v - 0.66 * w) / (0.50 * w)) ** 2 <= 1
            shape = (shape | horn) & ~bite
        return shape

    top = {'round': 2.5, 'horn': 2.3}[kind] * w
    neck_at = (2.25 if kind == 'round' else 1.95) * w

    def neck(x, y):
        u, v = f(x, y)
        return (u > neck_at) & (u < L - 4) & (np.abs(v) < 0.85)

    def head(x, y):
        u, v = f(x, y)
        return (u >= L - 4.2) & (u <= L + 0.5 * v) & (np.abs(v) < 1.25)

    on, n, h = cover(body), cover(neck, 0.45), cover(head, 0.45)
    if behind:                                          # its shadow on the boards, down and to the right
        sh = on | h
        T.shade(np.roll(np.roll(sh, 1, 0), 2, 1) & ~on & (XX > 1) & (YY > 0), 1.3)
        T.shade(np.roll(n, 2, 1) & ~on & (XX > 1), 0.8)
    u, v = f(XX, YY)
    ramp, mid = {'round': ('tn_studio_front', 6.6), 'horn': ('tn_studio_red', 4.8)}[kind]
    inner = cover(lambda x, y: body(x - 1, y) & body(x + 1, y) & body(x, y - 1) & body(x, y + 1), 0.5)
    lit = mid - 0.9 * v / w + 0.5 * (u / top - 0.5)
    T.put(on, ramp, whole(lit))
    T.put(on & ~inner, ramp, np.where(v < 0.1 * w, mid + 2.4, mid - 2.8))
    if kind == 'round':
        hx, hy = round(a[0] + 1.62 * w * (b[0] - a[0]) / L), round(a[1] - 1.62 * w)
        T.put((np.abs(XX - hx) <= 1) & (np.abs(YY - hy) <= 1) & ~((XX == hx + 1) & (YY == hy - 1)), 'tn_timber', 0.8)
        by, bx = round(a[1] - 0.62 * w), round(a[0] + 0.62 * w * (b[0] - a[0]) / L)
        T.put((YY == by) & (np.abs(XX - bx) <= 1), 'tn_timber', 2.0)
    else:
        guard = on & inner & (v > 0.12 * w) & (u > 0.5 * w) & (u < 1.9 * w)
        T.put(guard, 'tn_studio_red', 8.6)
        for at in (0.62, 1.4):
            by, bx = round(a[1] - at * w), round(a[0] + at * w * (b[0] - a[0]) / L)
            T.put((YY == by) & (np.abs(XX - bx) <= 1), 'tn_studio_steel', 1.4)
    T.put(n, 'tn_timber', np.where(u > top, 1.0, 0.6))
    T.put(h, 'tn_timber' if kind == 'round' else ramp, 7.2 if kind == 'round' else mid + 0.8)


def lamp(T, P):
    """A shaded lamp hanging from the ceiling, its shade tilted a little; the bulb's light shows at the lower rim."""
    x, y, r, h = P['lamp']
    T.put((XX == x) & (YY < y), 'tn_timber', 0.4)

    def shade_(a, b):
        t = (b - y) / h
        return (t >= 0) & (t <= 1) & (np.abs(a - x) <= 1.4 + (r - 1.4) * np.clip(t, 0, 1) ** 0.8)
    on = cover(shade_)
    T.put(on, 'tn_studio_teal', whole(4.6 - 2.4 * (XX - x) / r))
    rim = on & (YY >= y + h - 1.5)
    T.put(rim, 'tn_lamp', 8.6)
    T.put(cover(lambda a, b: ((a - x) / (0.55 * r)) ** 2 + ((b - y - h) / 2.0) ** 2 <= 1) & ~on, 'tn_lamp', 9.8)


def window(T, P):
    """A low window at the panel's edge: deep blue night, a dark wooded hill and two stars, in a pale frame."""
    x1, y0, y1, stars = P['window']
    T.put((XX <= x1 + 1) & (YY >= y0 - 1) & (YY <= y1 + 1), 'tn_timber', np.where(XX == x1 + 1, 2.2, 7.6))
    T.put((XX <= x1 + 2) & (YY == y1 + 1), 'tn_timber', 8.2)
    pane = (XX <= x1) & (YY >= y0) & (YY <= y1)
    T.put(pane, 'tn_dusk', whole(0.8 + 2.2 * (YY - y0) / (y1 - y0), 2))
    T.put(pane & (YY >= y1 - 6 + np.round(0.45 * XX + 0.8 * np.sin(XX * 1.9))), 'tn_studio_teal', 0.8)
    for x, y in stars:
        T.put((XX == x) & (YY == y), 'tn_studio_steel', 8.4)


# ---- the tape machine

def machine(T, P):
    """The cabinet at an angle: its lit front slants down to the right, its dark side shows on the left."""
    x0, x1, y0, y1, slant, side = P['machine']
    top, foot = y0 + slant * (XX - x0), y1 - 0.4 * slant * (XX - x0)
    top, foot = np.round(top), np.round(foot)
    front = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot)
    sx = (XX >= x0 - side) & (XX < x0)
    stop, sfoot = np.round(y0 - 0.5 * (x0 - XX)), np.round(y1 - 0.4 * (x0 - XX))
    T.shade((XX >= x0 - side - 3) & (XX < x0 - side) & (YY > y0 + 3) & (YY <= y1 - 2), 1.2)
    T.put(sx & (YY >= stop) & (YY <= sfoot), 'tn_timber', np.where(YY <= stop + 1, 4.0, 1.4))
    T.put(front, 'tn_timber', 2.4)
    T.put(front & (YY <= top + 1), 'tn_timber', np.where(YY == top, 7.0, 4.6))
    panel = (XX >= x0 + 1) & (XX <= x1 - 1) & (YY > top + 1) & (YY <= foot - P['plinth'])
    u, v = (XX - x0) / (x1 - x0), (YY - top) / (y1 - y0)
    T.put(panel, 'tn_studio_front', whole(6.8 - 1.5 * u - 1.8 * v, 2))
    T.put(panel & ((XX == x0 + 1) | (YY == top + 2)), 'tn_studio_front', 8.6)
    for dx, y, w, name, step in P['keys']:
        T.put((XX >= x0 + dx) & (XX < x0 + dx + w) & (YY >= y) & (YY < y + 2), name, step)
        T.put((XX >= x0 + dx) & (XX < x0 + dx + w) & (YY == y + 2), 'tn_studio_front', 2.2)
    x, y, w, h = P['level']
    T.put((XX >= x - 1) & (XX <= x + w) & (YY >= y - 1) & (YY <= y + h), 'tn_timber', 0.2)
    ax, ay = P['reels'][0][0], P['reels'][0][1]
    bx, by = P['reels'][1][0], P['reels'][1][1]
    for cx, cy, r in ((ax, ay, P['reels'][0][2]), (bx, by, P['reels'][1][2])):
        T.shade(panel & (((XX - cx - 1.4) / (r * 0.94)) ** 2 + ((YY - cy - 1.6) / r) ** 2 <= 1.0), 2.6)


def reel(im, x, y, r, pack, turn, light):
    """One reel at angle `turn`: a silver flange with three broad openings, tape wound out to `pack` of its radius
    behind it. Colours are averaged over each pixel, so that it turns smoothly; its rim stays on whole pixels."""
    dx, dy = (SX - x) / 0.94, SY - y
    d, a = np.hypot(dx, dy), np.arctan2(dy, dx)
    third = (a - turn + math.pi / 3) % (2 * math.pi / 3) - math.pi / 3        # -60..60 degrees from an opening's middle
    q = d / r
    open_ = (q > 0.34) & (q < 0.82) & (np.abs(third) * q < 0.40 * np.sqrt(np.clip((q - 0.26) / 0.3, 0, 1)) + 0.10)
    tone = 7.2 + 1.0 * np.cos(a + 2.4) - 1.4 * ((q > 0.86) & (np.cos(a + 2.4) < -0.2))
    col = colours('tn_studio_steel', whole(tone + light))
    behind = np.where((q < pack)[..., None], colours('tn_timber', np.full_like(q, 1.2 + light)),
                      colours('tn_studio_front', np.full_like(q, 4.4 + light)))
    col = np.where(open_[..., None], behind, col)
    col = np.where(((np.abs(SX - x) < 1) & (np.abs(SY - y) < 1))[..., None], colours('tn_timber', np.full_like(q, 0.6)), col)
    on = trim(cover(lambda p, s: np.hypot((p - x) / 0.94, s - y) <= r))
    im[on] = col.reshape(N, S, N, S, 3).mean((1, 3))[on]


def line(im, pts, name, step):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)))
        for i in range(n + 1):
            x, y = int(round(x0 + (x1 - x0) * i / max(1, n))), int(round(y0 + (y1 - y0) * i / max(1, n)))
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = colours(name, np.array(step, float))


def levels(im, P, p):
    """Three columns of small lights, green below and amber at the top, rising and falling a light at a time."""
    x, y, w, h = P['level']
    for i, seq in enumerate(LEVELS):
        n = round('abcdefgh'.index(seq[p]) * h / 7)
        for j in range(h):
            step = 0.0 if j >= n else 2.0 + 7.0 * (j / (h - 1)) ** 1.3
            for c in range(P['bar']):
                im[y + h - 1 - j, x + i * (P['bar'] + 1) + c] = colours('tn_studio_level', np.array(step))


# ---- the microphone

def microphone(T, P):
    """The big microphone, leaning on its stand: a mesh head in a bright frame, a brass collar, a teal body, brass foot."""
    foot, top, r = P['mic']
    f = local(foot, top)
    L = math.hypot(top[0] - foot[0], top[1] - foot[1])
    neck = 0.50 * L                                     # where the head begins, measured from the foot

    def width(u):
        dome = (L - u) / (0.95 * r)
        head = r * np.clip(1 - np.clip(1 - dome, 0, 1) ** 2.5, 0, 1) ** (1 / 2.5)
        body = r * (0.60 + 0.20 * np.clip(u / neck, 0, 1))
        return np.where(u > neck, head, np.where(u > neck - 2.2, 1.0 * r, np.where(u < 2.2, 0.50 * r, body)))

    def solid(x, y):
        u, v = f(x, y)
        return (u >= 0) & (u <= L) & (np.abs(v) <= width(u))
    # the stand: a straight steel tube from a clutch under the foot
    sx, sy = P['stand']
    T.put(cover(lambda x, y: (np.abs(x - sx) <= 1.0) & (y > sy)), 'tn_studio_steel', np.where(XX < sx, 6.0, 1.6))
    T.put(cover(lambda x, y: (np.abs(x - sx) <= 2.1) & (np.abs(y - sy) <= 2.1)), 'tn_studio_steel',
          np.where(XX < sx, 4.0, 1.0))
    on = trim(cover(solid))
    u, v = f(XX, YY)
    q = np.clip(v / np.maximum(1, width(u)), -1, 1)     # -1 left edge .. 1 right edge
    round_ = np.sqrt(1 - 0.96 * q * q)
    lit = -0.55 * q + 0.75 * round_
    head = on & (u > neck)
    inner = head & cover(lambda x, y: (np.abs(f(x, y)[1]) <= width(f(x, y)[0] + 1.3) - 1.5) & (f(x, y)[0] > neck))
    # the mesh: a hole at every second pixel of every second row, shifted from row to row, so no four make a plus
    mesh = 1.9 + 4.6 * lit - 1.6 * ((YY % 2 == 0) & ((XX + YY // 2) % 2 == 0))
    T.put(head, 'tn_studio_steel', np.where(q < 0.1, 9.4, np.where(q < 0.75, 6.4, 4.2)))
    T.put(inner, 'tn_studio_steel', whole(np.clip(mesh, 0.6, 8.0)))
    body = on & (u <= neck - 2.2)
    T.put(body, 'tn_studio_teal', whole(1.2 + 4.6 * lit))
    T.put(body & (q > -0.95) & (q < -0.36), 'tn_studio_teal', 7.6)
    collar = on & (u <= neck) & (u > neck - 2.2)
    T.put(collar | (on & (u < 2.2)), 'tn_lamp', whole(3.0 + 5.6 * lit))
    # lamplight along the left edge
    T.put(on & (q < -0.78) & (u <= neck), 'tn_lamp', 9.0)


# ---- the plan

PLAN = {
    True: dict(wall=4.4, grain=1.1, seam=1.3, seams=[0, 6, 13, 19, 27, 33, 41, 47, 55, 61, 64], floor=58,
               lamp=(4, 1, 5.2, 5), pool=(7, 15, 24, 2.8), window=(7, 24, 45, [(2, 28), (5, 32)]),
               guitars=[('round', (40, 25), (34.6, 0), 5.2), ('horn', (51, 25), (56, 1), 4.8)],
               machine=(34, 63, 27, 65, 0.10, 4), plinth=5, reels=[(43.5, 40.5, 8.3), (55.5, 50.5, 6.2)],
               level=(54, 34, 8, 8), bar=2, heads=(39, 54), keys=[(3, 57, 2, 'tn_studio_teal', 5.0)],
               mic=((25, 46), (17, 5), 8.4), stand=(26, 49)),
    False: dict(wall=2.9, grain=0.5, seam=0.6, seams=[0, 6, 13, 19, 27, 33, 41, 47, 55, 61, 64], floor=59,
                lamp=(5, 2, 5.4, 5), pool=(6, 14, 16, 2.6),
                guitars=[('horn', (56, 27), (60, 3), 4.6), ('round', (5, 54), (8.0, 28), 4.8)],
                machine=(36, 63, 31, 63, 0.10, 3), plinth=3, reels=[(44.5, 43.5, 7.5), (55.5, 51.5, 5.8)],
                level=(54, 37, 8, 7), bar=2, heads=(40, 55), keys=[],
                mic=((27, 57), (20, 26), 7.0), stand=(28, 60)),
}
# each column's height by pose, a (none) to h (full): two phrases while the tape runs, low at rest
LEVELS = ('ccccdeffedcdefgggfedccccccccccccc'[:32], 'bbbbcdefffeddefghgfedcbbbbbbbbbbb'[:32],
          'bbbbbcdeedccdeffeedcbbbbbbbbbbbbb'[:32])
RUN = {p: v for p, v in zip(range(3, 20), (6, 12, 18, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 18, 14, 8, 4))}
BACK = {p: v for p, v in zip(range(21, 31), (10, 20, 30, 35, 35, 35, 35, 35, 30, 15))}


def wound(p):
    """How far the tape has run at pose p, in degrees of the small reel's turn: forward, then back to nothing."""
    fwd = sum(v for q, v in RUN.items() if q <= p)
    return fwd - sum(v for q, v in BACK.items() if q <= p)


def warmth(p):
    """The lamp's light, 0..1: it warms as the take begins and settles while the tape winds back."""
    return float(ease((p - 1) / 8) * ease((30 - p) / 9))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        B = Tones()
        wall(B, P)
        for g in P['guitars']:
            guitar(B, *g)
        if 'window' in P:
            window(B, P)
        floor(B, P)
        lamp(B, P)
        machine(B, P)
        M = Tones()
        microphone(M, P)
        _STILL[art] = B, M
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    B, M = still(art)
    im = np.zeros((N, N, 3))
    x, y, reach, up = P['pool']
    g = np.exp(-((XX - x) / reach) ** 2 - ((YY - y) / (1.1 * reach)) ** 2)
    if not art:
        g = g * ease((15 - XX) / 7 + 0.0) + g * (1 - ease((15 - XX) / 7)) * ease((YY - 27) / 6)
    swing = 0.7 * whole(warmth(p), 8) * (1.0 if art else ease((10 - XX) / 3 + ease((YY - 28) / 5)))
    lift = g * (up + swing)
    flat = (B.name == B.index('tn_lamp')) | (B.name == B.index('tn_dusk'))
    B.lay(im, np.where(flat, 0, whole(lift, 2 if not art else 2)))
    total = wound(p)
    part = total / sum(RUN.values())
    (ax, ay, ar), (bx, by, br) = P['reels']
    hx, hy = P['heads']
    line(im, [(ax - 0.9 * ar, ay + 2), (hx, hy), (hx + 6, hy + 1), (bx - 2, by + br)], 'tn_timber', 0.8)
    for i in (0, 1):                       # the head block over the tape, and its shade
        for c in range(4):
            im[hy - 2 + i, hx + 1 + c] = colours('tn_studio_steel', np.array(8.6 - 2.4 * i))
    reel(im, ax, ay, ar, 0.84 - 0.16 * part, math.radians(20 + total * 0.8), 0.0)
    reel(im, bx, by, br, 0.36 + 0.28 * part, math.radians(75 + total), -0.4)
    levels(im, P, p)
    M.lay(im, 0.35 * swing)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'tape')


if __name__ == '__main__':
    assert sum(RUN.values()) == sum(BACK.values()) and all(len(s) == BEATS for s in LEVELS)
    skies = {'boards': [(y, pk.shade('tn_timber', 3.3)) for y in (0, 14, 28)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
