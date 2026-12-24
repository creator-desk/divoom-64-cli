"""little-havana: Little Havana, the Florida series' sunny street corner.

The picture. A warm late afternoon on a street corner, seen from the pavement across from it. On the left, close to us,
a small stucco building in butter yellow with a turquoise foot, a row of clay tiles along its roof and bougainvillea
spilling over the edge. Under a coral and cream awning its coffee window stands open on a cool dark room. Behind the
counter a server in a teal apron pours coffee from a small steel jug into a row of tiny white cups, and a customer in a
red top stands at the counter's end with her own. Round the corner is the park: a broad old shade tree, and under it
four friends at a table playing dominoes, white tiles on a painted top. A green parrot sits on the wire that runs from
the building's corner out of the picture, against a clear deep blue sky. Everyone is in ordinary present-day clothes.
The place is invented: no real facade, no name, sign, flag or lettering anywhere.

Something alive. The coffee runs from the jug in a thin amber thread and each cup steams once it is filled. The customer
lifts her cup, sips and sets it down. The domino players reach in turn and lay a tile each, then sweep the tiles
together and start again. The parrot sidles along the wire and looks down. The tree's leaves, and their shade on the
ground, lean a pixel and come back.

The loop. 48 frames at 200 ms on the shared beat of three frames, two that may change and one that holds, so there are
32 poses. Frame 0: the server pours the first cup, the players sit over three tiles. Three cups are poured in turn
(serve), three tiles are laid (dominoes), the jug is set down and the steam rises (STEAM_AT) while the customer sips;
then the tiles are swept up, the jug is lifted to the first cup again, and all is as in frame 0.

How it is drawn. The people, the jug and the parrot are hand-drawn sprites placed by whole pixels; arms are two
parts of a fixed length each with the elbow between them, so that a hand holds its cup or jug at one arm's length. Place holds where everything stands in each
version. The tree is a dark crown with overlapping billows lit on their sunny side.

The face. The building and the tree stay below row 26, the clock and the date have the still sky to themselves, and
the wire climbs to the right so that the parrot sits beside the date: nothing changes at x 10-54 above row 28. The art
version raises the roof and the tree and brings the street up the panel.

The series' look (manatee_spring.py): its clock and date pair (TEXT), its sky and its broadleaf greens. This picture
adds the fl_havana_ ramps: butter, turquoise, coral, clay and cream for stucco, paint and tiles, the deep shade inside
the window, the pavement and the bougainvillea.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'little-havana'
FRAMES, SPEED = 48, 200
META = {"title": "Little Havana", "category": "creative",
        "description": "A coffee window pours tiny cups of cafecito on a sunny corner in Little Havana, with friends "
                       "playing dominoes in the park and a parrot on the wire. #florida #cafecito #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

pk.register_ramps({
    # the series' own (manatee_spring.py): the clear sky, and the broadleaf greens
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    'fl_cypress': pk.make_ramp(['#071A18', '#0E2C22', '#17402A', '#225A32', '#33743A', '#4E9044', '#78AE52',
                                '#A8CC6E']),
    # sun-warmed stucco and paint, from the shade to full late sun
    'fl_havana_butter': pk.make_ramp(['#6E3C46', '#A8683E', '#DC9C48', '#F4C463', '#FFDC86', '#FFF0BC']),
    'fl_havana_aqua': pk.make_ramp(['#0C3850', '#126A7C', '#1E9A9E', '#4CC4B8', '#96E2CE', '#D6F6E4']),
    'fl_havana_coral': pk.make_ramp(['#581A38', '#9C3044', '#DA4E48', '#F67C62', '#FFB096', '#FFDCC8']),
    'fl_havana_clay': pk.make_ramp(['#3E1A2E', '#7A3436', '#B4543C', '#DC8050', '#F6B27C', '#FFDCAE']),
    'fl_havana_cream': pk.make_ramp(['#6A4C62', '#A8808A', '#DCBCA8', '#F8E2C4', '#FFF6E2']),
    # the deep shade under the awning and inside the window
    'fl_havana_deep': pk.make_ramp(['#1A1226', '#2E1A2C', '#4C2A34', '#78463C', '#A86C4C', '#D69C68']),
    # pavement and the park's ground
    'fl_havana_pave': pk.make_ramp(['#5A4460', '#8A6874', '#C0907C', '#E4BC90', '#F6E0BC']),
    # bougainvillea
    'fl_havana_bloom': pk.make_ramp(['#5A1450', '#9C1E6A', '#D83488', '#F868A8', '#FFA8CC']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- noise and painting (as in manatee_spring.py)

def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1, features about `scale` pixels across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def sstep(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def box(im, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(im, x, y, c(x, y) if callable(c) else c)


def stamp(im, x0, y0, rows, legend):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                put(im, x0 + i, y0 + j, legend[ch])


def elbow(a, b, upper, fore):
    """The elbow of an arm between shoulder and hand, both parts at their own length, below the line of a reach to the right."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(math.hypot(dx, dy), .1)
    along = (upper ** 2 - fore ** 2 + far ** 2) / (2 * far)
    out = math.sqrt(max(upper ** 2 - along ** 2, 0))
    side = 1 if dx > 0 else -1
    return a[0] + (dx * along - side * dy * out) / far, a[1] + (dy * along + side * dx * out) / far


def limb(im, a, b, lit, shade):
    """Half an arm, two pixels thick: lit on its upper or left side, shaded on the other."""
    (xa, ya), (xb, yb) = [tuple(int(math.floor(c + 0.5)) for c in q) for q in (a, b)]
    flat = abs(xb - xa) >= abs(yb - ya)
    for c, d in ((shade, 1), (lit, 0)):
        for x, y in pk.line(xa, ya, xb, yb):
            put(im, x + d * (not flat), y + d * flat, c)


def dim(im, x, y, c, a):
    """Shade: multiply toward the colour c by a."""
    if 0 <= x < N and 0 <= y < N:
        im[y, x] *= 1 - a + a * arr(c) / 255.0


SHADE = '#8C6CA0'        # what the late sun's shadows leave of a colour


# ---- where things stand, for the art version and for the face

class Place:
    def __init__(self, art):
        self.art = art
        self.roof = 9 if art else 26          # the parapet's top row
        self.awn = (17, 25) if art else (28, 33)
        self.win = (4, 28)                    # the window opening's first and last column
        self.ledge = 45 if art else 50        # the counter's top row
        self.head = 27 if art else 34         # the top row of the server's hair
        self.walk = 59 if art else 61         # where the wall meets the pavement
        self.guest = 35 if art else 39        # the top row of the customer's hair
        self.table = 46 if art else 50        # the domino table's back edge
        self.tree = (17, 33) if art else (29, 39)
        self.wire = ((40, 13), (66, 9)) if art else ((41, 27), (66, 17))
        self.bird = 52 if art else 56         # the parrot's first column


CORNER = 37              # the building's last sunny column


def sky_stops(art):
    if art:
        return [(0, ramp('fl_sky', 1.2)), (12, ramp('fl_sky', 2.4)), (26, ramp('fl_sky', 4.4)),
                (40, ramp('fl_sky', 7.0)), (63, ramp('fl_sky', 7.0))]
    return [(0, ramp('fl_sky', 1.4)), (12, ramp('fl_sky', 2.2)), (25, ramp('fl_sky', 2.9)), (34, ramp('fl_sky', 5.4)),
            (63, ramp('fl_sky', 6.6))]


# ---- the park

def park(im, g):
    t = g.table
    far = t - 8
    # houses on the park's far side, under the tree
    box(im, 38, far - 9, 47, far + 6, lambda x, y: ramp('fl_havana_coral', 4.7 - 0.12 * (y - far)))
    box(im, 38, far - 10, 47, far - 10, ramp('fl_havana_cream', 8))
    box(im, 48, far - 7, 63, far + 6, lambda x, y: ramp('fl_havana_aqua', 4.2 - 0.1 * (y - far)))
    box(im, 48, far - 8, 63, far - 8, ramp('fl_havana_cream', 7))
    box(im, 43, far - 4, 44, far - 1, ramp('fl_havana_aqua', 3))      # a shutter
    # a hedge, then the paved ground
    for x in range(38, N):
        h = int(x in (41, 42, 43, 44, 51, 58, 59))
        for y in range(far + 1 - h, far + 7):
            put(im, x, y, ramp('fl_cypress', 4.6 - 0.35 * (y - far) + 2.2 * (y <= far + 1 - h)))
    box(im, 38, far + 7, 63, 63, lambda x, y: ramp('fl_havana_pave', 6.1 - 0.04 * (y - far)))


def dapple(im, g, s):
    """The tree's shade on the ground, with pools of sun that stir by a pixel (s)."""
    for y in range(g.table - 1, N):
        for x in range(38, N):
            edge = 41 + 5 * float(vn(y, 3, 3.0, 14)) + max(0, y - 56) * 1.5
            v = float(vn((x - s) * 0.7, y * 1.9, 3.0, 21))
            if x >= edge and v < 0.60:
                dim(im, x, y, SHADE, 0.72)


def tree(im, g, sway):
    """A broad old shade tree over the table: a dark crown, then overlapping billows lit on their sunny upper left."""
    y0, y1 = g.tree
    for y in range(y1 - 5, g.table + 7):                      # the trunk at the panel's edge
        for x, s in ((61, 6.5), (62, 4.6), (63, 3.2)):
            put(im, x - (y < y1 + 1), y, ramp('fl_havana_clay', s - 1.8))
    k = (y1 - y0) / 16.0
    cx, cy, rx, ry = 58.0, y0 + 10.5 * k, 18.0, 9.5 * k

    def inside(x, y):
        v = 0.34 * (float(vn(x, y, 3.0, 33)) - 0.5)
        return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 + v < 1 and y <= y1 - 1.6 * float(vn(x, 1, 2.0, 5))

    for y in range(y0 - 3, y1 + 2):
        for x in range(38, N):
            if inside(x, y):
                put(im, x, y, ramp('fl_cypress', 2.2))
    rnd = np.random.RandomState(12)
    billows = sorted([(rnd.uniform(40, 66), rnd.uniform(-1, 1), rnd.uniform(2.6, 4.4)) for _ in range(34)],
                     key=lambda b: b[1])
    for i, (bx, v, r) in enumerate(billows):
        by = cy + v * ry * 0.95
        dx = sway if i % 4 == 1 else 0
        rr = r * max(0.62, k)
        base = 4.4 - 1.6 * v - 0.06 * (bx - 46)
        for y in range(int(by - rr) - 1, int(by + rr) + 2):
            for x in range(int(bx - r) - 1, int(bx + r) + 2):
                d = ((x - bx) / r) ** 2 + ((y - by) / rr) ** 2
                if d < 1 and inside(x - dx, y):
                    lit = -(x - bx) / r * 1.1 - (y - by) / rr * 2.2
                    put(im, x, y, ramp('fl_cypress', min(9.6, max(1.6, base + lit))))


# Domino players: each a small seated figure; no face detail.
SKIN = {'a': ('#E0A274', '#B87450'), 'b': ('#B87850', '#8A5238'), 'c': ('#8E5A3E', '#663C2C'),
        'd': ('#EDB88C', '#C48660')}
LEFT = ['.hhh..', 'hhhss.', 'hhsss.', '.Sss..', '.cc...', 'cccc..', 'cccC..s', 'CccCSss', 'Cccc..', 'tttt..', 'ttttt.', '...tt.',
        '...tt.', '...ff.']
LEFT_REACH = ['.hhh..', 'hhhss.', 'hhsss.', '.Sss..', '.ccc..', 'ccccc.', 'cccccSSsss', 'Cccc....s', 'Cccc..', 'tttt..', 'ttttt.',
              '...tt.', '...tt.', '...ff.']
BACK = ['.hhh.', 'hhhhh', 'sssss', 'seses', '.ssS.', 'ccccc', 'cccCc', 'cccCc']


def legend(skin, hair, shirt, shade, legs):
    return {'s': SKIN[skin][0], 'S': SKIN[skin][1], 'h': hair, 'c': shirt, 'C': shade, 't': legs, 'f': '#E8D8D0',
            'e': '#2A1620'}


# the played tiles: two pixels each, lying along or across, a gap between them; in the order they are laid
TILES = [((50, 2), (51, 2)), ((53, 2), (54, 2)), ((48, 2), (48, 3)), ((56, 2), (56, 3)), ((50, 4), (51, 4)), ((53, 4), (54, 4))]


def dominoes(im, g, p):
    t = g.table
    lc = legend('c', '#D8D0D0', '#F4ECD8', '#C8B0B4', '')
    stamp(im, 46, t - 8, BACK, lc)
    stamp(im, 53, t - 8, BACK, legend('a', '#4A2A28', '#E85C50', '#B03848', ''))
    box(im, 46, t, 57, t + 4, ramp('fl_havana_aqua', 2.6))            # the table: a painted top with a wooden rim
    box(im, 45, t + 5, 58, t + 5, ramp('fl_havana_clay', 7))
    for x in (47, 56):
        box(im, x, t + 6, x, t + 10, ramp('fl_havana_clay', 2.4))
    for x in (47, 48, 49, 54, 55, 56):                        # each player's own tiles stand before him
        put(im, x, t, '#E4D8D4')
    n = 3 + (p >= 4) + (p >= 10) + (p >= 16)
    if p >= 26:
        n = 3
    for tile in TILES[:n]:
        for x, dy in tile:
            put(im, x, t + dy, '#FFFDF2')
    la = legend('b', '#3A2230', '#F0B848', '#B87838', '#34406C')
    lb = legend('d', '#C8C0C8', '#4C8CC8', '#34609C', '#3C3450')
    L = LEFT_REACH if 8 <= p <= 11 or 23 <= p <= 27 else LEFT
    R = LEFT_REACH if 2 <= p <= 5 or 23 <= p <= 27 else LEFT
    if 14 <= p <= 17:                                                 # the grey-haired one reaches across
        stamp(im, 50, t, ['cc', '.SS', '..ss'], lc)
    for x in (40, 61):                                                # their stools
        box(im, x, t + 6, x + 2, t + 6, ramp('fl_havana_clay', 5))
        box(im, x, t + 7, x, t + 10, ramp('fl_havana_clay', 2.4))
    stamp(im, 40, t - 4, L, la)
    for j, row in enumerate(R):
        for i, ch in enumerate(row):
            if ch in lb:
                put(im, 63 - i, t - 4 + j, lb[ch])


# ---- the corner building

def awning_x(g):
    return g.win[0] - 3, g.win[1] + 3


def building(im, g):
    r = g.roof
    a0, a1 = g.awn
    x0, x1 = g.win
    box(im, 0, r + 2, CORNER, g.walk - 1, lambda x, y: ramp('fl_havana_butter', 4.45 + 0.5 * float(vn(x, y, 9.0, 4)) - 0.012 * (y - r)))
    box(im, CORNER + 1, r + 2, CORNER + 2, g.walk - 1, lambda x, y: ramp('fl_havana_butter', 3.0))
    # the turquoise foot of the wall
    d = g.ledge + 4
    box(im, 0, d, CORNER, g.walk - 1, lambda x, y: ramp('fl_havana_aqua', 3.1 - 0.1 * (y - d)))
    box(im, 0, d, CORNER, d, ramp('fl_havana_aqua', 7.6))
    box(im, CORNER + 1, d, CORNER + 2, g.walk - 1, ramp('fl_havana_aqua', 2.4))
    for y in range(d + 1, g.walk):                            # her shadow on it
        for x in range(36, CORNER + 1):
            dim(im, x, y, SHADE, 0.7)
    # the parapet's clay tiles
    for x in range(0, CORNER + 4):
        put(im, x, r, ramp('fl_havana_clay', 8.0 if x % 3 else 6.0))
        put(im, x, r + 1, ramp('fl_havana_clay', 5.6 if x % 3 else 3.6))
        dim(im, x, r + 2, SHADE, 0.7)
    # the pavement
    box(im, 0, g.walk, 63, 63, lambda x, y: ramp('fl_havana_pave', 6.0 - 0.5 * (y - g.walk)))
    for y in range(g.walk + 2, N):                            # the roofs behind us shade its near edge
        for x in range(0, 40 - 2 * (y - g.walk)):
            dim(im, x, y, SHADE, 0.6)
    # the window: deep shade, a shelf of cups and the coffee machine's glow at the back
    box(im, x0 - 1, a1 + 1, x1 + 1, g.ledge, ramp('fl_havana_aqua', 7.2))
    box(im, x0, a1 + 1, x1, g.ledge - 1, lambda x, y: ramp('fl_havana_deep', 2.2 + 0.10 * (y - a1) + 0.05 * (x - x0)))
    # the awning's shadow slants down the wall to the right
    for y in range(a1 + 1, a1 + 5):
        for x in range(x1 + 2, min(CORNER, x1 + 5 + (y - a1 < 3)) + 1):
            dim(im, x, y, SHADE, 0.7)


def shelf(im, g):
    y = g.head + (4 if g.art else 3)
    box(im, 18, y, 28, y, ramp('fl_havana_deep', 6.0))
    for x, h in ((19, 2), (22, 3), (25, 2)):
        box(im, x, y - h, x + 1, y - 1, ramp('fl_havana_cream', 4.6))


def awning(im, g):
    a0, a1 = g.awn
    xa, xb = awning_x(g)
    h = a1 - a0
    for y in range(a0, a1 + 1):
        out = (y - a0) / h
        l, r = xa + round(2 * (1 - out)), xb - round(2 * (1 - out))
        for x in range(l, r + 1):
            u = (x - 16) / (0.86 + 0.14 * out) + 16
            stripe = (u + 23) % 10 < 5.6
            s = 8.0 - 1.6 * out - (1.8 if y >= a1 - 1 else 0)
            if y == a1 and (x - xa) % 5 == 4:                 # its scalloped hem shows the shade behind
                put(im, x, y, ramp('fl_havana_deep', 2.4))
                continue
            put(im, x, y, ramp('fl_havana_coral', s - 2.5) if stripe else ramp('fl_havana_cream', s - 1.3))


def ledge(im, g):
    x0, x1 = g.win
    y = g.ledge
    box(im, x0 - 3, y, x1 + 3, y, ramp('fl_havana_cream', 9.5))
    box(im, x0 - 3, y + 1, x1 + 3, y + 1, ramp('fl_havana_cream', 5.4))
    for x in range(x0 - 2, x1 + 5):
        dim(im, x, y + 2, SHADE, 0.75)
        dim(im, x + 1, y + 3, SHADE, 0.45)


def blooms(im, g):
    """Bougainvillea spilling over the parapet at the left."""
    r = g.roof
    for y in range(r - 4, r + 11):
        for x in range(0, 12):
            d = ((x + 1) / 10.0) ** 2 + ((y - r - 1) / (8.0 if y > r else 4.5)) ** 2 + 0.9 * (float(vn(x, y, 2.6, 8)) - 0.5)
            if d < 1:
                v = float(vn(x, y, 1.9, 9))
                c = ramp('fl_cypress', 4.5) if v < 0.3 else ramp('fl_havana_bloom', 4 + 4.6 * v - 0.16 * (y - r))
                put(im, x, y, c)


# ---- the people at the window

SERVER = ['...kkkk...',
          '..kkkkkk..',
          '.kkhssskk.',
          '.kssssssk.',
          '.ksessesk.',
          '..snssns..',
          '..ssmmsS..',
          '...sssS...',
          '....SS....',
          '.cccwwccC.',
          'ccCaccacCC',
          'ccCaaaacCC',
          'ccCaaaacCC',
          'ccCaaaacCC',
          'ccCaaaacCC',
          'ccCaaaacCC',
          'ccCaaaacCC',
          'ccCaaaacCC']
WHO = {'k': '#6A3A34', 'h': '#8A5240', 's': '#D8966C', 'S': '#A86448', 'e': '#1E1018', 'm': '#9A4A40', 'n': '#C07C58', 'c': '#F6E8D2',
       'C': '#C8A8A4', 'w': '#D8966C', 'a': '#1E8C94'}
POT_UP = ['..o...', '.lgG..', 'olgGGl', 'olgG..', '.lgG..']
POT_TIP = ['.oo....', 'o.lg...', 'olllgG.', '.glggGG', '..ggG.G']
METAL = {'l': '#F4F4F0', 'g': '#B4BCC8', 'G': '#7C8498', 'o': '#A0683C'}
CUPS = (18, 22, 26)
UPPER, FORE = 5, 7        # the server's arm, shoulder to elbow and elbow to hand: the same in every pose
SPOUT = 6                 # the spout's column in POT_TIP


def serve(p):
    """Which cup the server's pot is over (0..2), and whether it pours."""
    if p >= 30 or p <= 4:
        return 0, True
    if p <= 5:
        return 1, False
    if p <= 10:
        return 1, True
    if p <= 11:
        return 2, False
    if p <= 16:
        return 2, True
    if p <= 27:
        return -0.6, False
    return 0, False


def cup(im, x, y):
    stamp(im, x - 1, y - 3, ['www', 'wwv', '.v.'], {'w': '#FFFEF6', 'v': '#CFC4D4'})


def server(im, g, p):
    i, pours = serve(p)
    hx, hy = 4, g.head
    rows = SERVER[:g.ledge - hy]
    stamp(im, hx, hy, rows, WHO)
    cx = CUPS[0] + (CUPS[1] - CUPS[0]) * i
    for x in CUPS:
        cup(im, x, g.ledge)
    top = g.ledge - (11 if g.art else 10)
    px = int(cx) - SPOUT
    stands = 18 <= p <= 26                                    # the jug stands on the counter, her arm hangs behind it
    if not pours:
        px, top = px + 1, g.ledge - (5 if stands else 8)
    if p in (17, 27, 28, 29):                                 # lifted close to her
        px, top = CUPS[0] - SPOUT + 1, g.ledge - (11 if g.art else 10)
    hand = (px, top + 2)
    a = hx + 7, g.ledge - (7 if g.art else 6)               # her shoulder
    e = (a[0] + 1, a[1] + UPPER) if stands else elbow(a, hand, UPPER, FORE)
    limb(im, a, e, WHO['c'], WHO['C'])
    if not stands:
        limb(im, e, hand, WHO['s'], WHO['S'])
    stamp(im, px, top, POT_TIP if pours else POT_UP, METAL)
    if not stands:
        stamp(im, hand[0] - 1, hand[1] - 1, ['ss.', 'sss', 'sS.'], WHO)
    if pours and p != 30:
        for y in range(top + 5, g.ledge - 3):
            put(im, px + SPOUT, y, '#C87838' if y > top + 5 else '#E89C50')


STEAM_AT = [(3, 19), (9, 23), (15, 27)]


def steam(im, g, p):
    """A soft curl over each cup once it is poured; it sways a pixel every third pose and thins away."""
    for i, (a, z) in enumerate(STEAM_AT):
        e = sstep((p - a) / 4.0) * (1 - sstep((p - z + 4) / 4.0))
        h = (6, 4, 8)[i]
        for j in range(h):
            c = CUPS[i] + 0.9 * math.sin(j * 0.95 - (p // 3) * 0.8 + 2.0 * i)
            w = 0.7 + 0.08 * j
            for x in range(int(c) - 2, int(c) + 4):
                q = max(0.0, 1 - abs(x - c) / (w + 0.5))
                put(im, x, g.ledge - 4 - j, '#F2DED4', 0.62 * e * q * (1 - j / (h + 0.5)) ** 0.6)


GUEST = ['.hhhh..',
         'hhhhhh.',
         'sshhhhh',
         'ssshhhh',
         'ssshhhh',
         '.sShhh.',
         '..SSh..',
         '.cccccC',
         'cccccCC',
         'cccccCC',
         'cccccCC',
         'cccccCC',
         'cccccCC',
         '.ccccC.',
         '.ttttT.',
         '.ttttT.',
         '.tttTT.',
         '.tttTT.',
         '.tt.TT.',
         '.tt.TT.',
         '.tt.TT.',
         '.tt.TT.',
         '.tt.TT.',
         '.ff.FF.',
         'fff.FF.']
GUEST_C = {'h': '#5A2C28', 's': '#B87850', 'S': '#8C5438', 'c': '#F05A50', 'C': '#B03848', 't': '#34589C', 'T': '#223C78',
           'f': '#FFF2DC', 'F': '#C8A8A4'}


def guest(im, g, p):
    """A customer stands at the end of the counter with her own small cup."""
    x, y = 32, g.guest
    for j in range(5):                                        # her long soft shadow
        for i in range(0, 16 - 2 * j):
            dim(im, x + 4 + i + 2 * j, g.walk + 2 + j // 2, SHADE, 0.35)
    stamp(im, x, y, GUEST, GUEST_C)
    up = 20 <= p <= 25
    mid = p in (19, 26)
    if up or mid:
        hx, hy = x - 2, y + (5 if up else 7)
    else:
        hx, hy = x - 2, g.ledge - 2
    box(im, x - 2, g.ledge - 1, x - 1, g.ledge - 1, GUEST_C['S'])      # her far hand rests on the counter
    a = x + 4, y + 8                                          # her shoulder, her elbow, her hand on the cup
    e = elbow(a, (hx + 1, hy), 4, 4)
    limb(im, e, (hx + 1, hy), GUEST_C['s'], GUEST_C['S'])
    limb(im, a, e, GUEST_C['c'], GUEST_C['C'])
    stamp(im, hx - 1, hy - 1, ['ww', 'wv'], {'w': '#FFFEF6', 'v': '#CFC4D4'})


def plant(im, g):
    """A clay pot of broad leaves by the wall."""
    y = g.walk + 1
    stamp(im, 3, y - 5, ['rrrrrr', '.oooO.', '.oooO.', '.ooOO.', '..oO..'],
          {'r': ramp('fl_havana_clay', 8), 'o': ramp('fl_havana_clay', 6), 'O': ramp('fl_havana_clay', 3.6)})
    leaf = ['...l....l.', '.l.Ll..lL.', '.lLlL.lLd.', 'l.LrLlLd.l', 'LLdLLrLLLd', '.dLdLLdLd.', '...dLdLd..']
    leaf = leaf if g.art else leaf[2:]
    stamp(im, 1, y - 5 - len(leaf), leaf, {'l': ramp('fl_cypress', 9), 'L': ramp('fl_cypress', 6.6),
                                           'd': ramp('fl_cypress', 3.6), 'r': ramp('fl_havana_coral', 6)})


# ---- the parrot on the wire

PARROT = {
    'up': ['...ggg.', '..gyyeb', '..gyybb', '..Ggyg.', '.GGggg.', '.GGggy.', '.gGgg..', '.GGg...', '.BG....', 'BB.....', 'B......'],
    'down': ['.......', '...ggg.', '..Ggyye', '.GGgybb', '.GGgggb', '.GGggy.', '.gGgg..', '.GGg...', '.BG....', 'BB.....', 'B......'],
}
PLUME = {'g': '#4CC848', 'G': '#1E8848', 'y': '#B4EC54', 'e': '#141020', 'b': '#FFB03C', 'B': '#1C6CC0'}


def wire_row(g, x):
    (xa, ya), (xb, yb) = g.wire
    u = (x - xa) / (xb - xa)
    return int(round(ya + (yb - ya) * u + 6.0 * u * (1 - u)))


def bird(im, g, p):
    x = g.bird - (1 + g.art if 12 <= p <= 21 else 1 if p in (11, 22) else 0)
    stamp(im, x, wire_row(g, g.bird + 3) - 8, PARROT['down' if 14 <= p <= 18 or 27 <= p <= 29 else 'up'], PLUME)


def wire(im, g):
    for x in range(g.wire[0][0], N):
        put(im, x, wire_row(g, x), '#0A1640', 0.9)


# ---- one pose

# the breeze: the leaves and their shade lean a pixel and come back, twice a loop
def breeze(p):
    return 1 if 6 <= p <= 11 or 20 <= p <= 26 else 0


def frame_at(p, art):
    g = Place(art)
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y] = arr(pk.stops_colour(sky_stops(art), y))
    park(im, g)
    building(im, g)
    dapple(im, g, breeze(p))
    tree(im, g, breeze(p))
    dominoes(im, g, p)
    wire(im, g)
    blooms(im, g)
    shelf(im, g)
    server(im, g, p)
    steam(im, g, p)
    awning(im, g)
    ledge(im, g)
    for x in CUPS:
        cup(im, x, g.ledge)
    plant(im, g)
    guest(im, g, p)
    bird(im, g, p)
    return im


# the picture's colours, six hex digits each: fixed, so that a change to one figure moves no colour elsewhere
PALETTE = ('0B1C4B0F2C7D103C98113224123E9B12429F1337261410201444A2147080147583153C281548A8164CAC167886167C89174FB0'
           '183A8C18422B18818C1952B21A482C1C57B51C6CC01D4E2E1E10181E88481E8C941F5DBA205430223C78245C32249FA22667C1'
           '28633528A3A42A16202C6A372CA7A62D71C830ABA831713934406C34589C34609C351E2E35773B3B7D3D3C22303C3450428440'
           '4426324789414828334A2A284B2A344C8CC84CC8484F2C35532E3556303657353D5933365A2C285A98485C3A405D3537603F45'
           '613738643E4165444B663C2C682C346844466A3A346A484D6E4D526F4C4F734B5973545974515478463C78D6C57957597A5059'
           '7C545E7C84987D5F627F5D5E81889B82545B846567854E32863A3786595E86B75A87DCCA895C5F896B6C8A52388B5F618D6768'
           '8E5A3E8F6F6F914138955D38957675986D6A9A4A409A7C7B9B643B9F3244A0683CA08381A2736CA67148A73545A84E3BA86448'
           'A88C89AA8079AB694DAE6E54B03848B09591B3755CB37940B4BCC8B4EC54B57A61B5887AB87838B87850B89394B98069BABFC9'
           'BE9A96BF8973C07C58C0907CC1C3CBC26343C28243C48660C5977FC79980C87838C8A8A4C8B0B4C8C0C8C9C8CCCA7E40CA9D82'
           'CC8146CD3082CEA284CFA491CFC4D4D4774CD4B2A3D83689D8966CD8D0D0DA9B73DC8050DDA37FDE554CDEA784E04190E0A274'
           'E0C2ACE1A44EE1AF90E25A4EE3A850E4B69BE4C6B0E64B96E65D50E66254E6D8D2E7CBB3E89C50E89F56E99966EB6957EBD1B7'
           'EDB88CEE589EEF705CEFD6BBF05A50F0B848F361A4F3EEE9F4ECD8F4F1ECF4F4F0F57A61F66EABF6B27CF6E8D2F9E6CAFA82B7'
           'FEF2DCFFB03CFFFDF2FFFEF6')
# colours halfway between two of them, each with the one it takes
TIES = ('19452B>1A482C 2F6D38>317139 33743A>35773B 387A3C>3B7D3D 402431>442632 462732>482833 4C2C37>4B2A34 '
        '4D2B35>4B2A34 502F39>532E35 5A3539>593336 5B3437>593336 5B3438>593336 5C363C>5D3537 5E3C43>603F45 '
        '603C41>5C3A40 613B3D>5C3A40 613B3E>5C3A40 613B3F>5C3A40 613D42>603F45 623E43>603F45 663B39>6A3A34 '
        '664144>643E41 674143>643E41 735356>735459 7C5A5C>795759 7F8699>7C8498 866260>895C5F E34693>E64B96 ')
INKS = np.array([rgb('#' + PALETTE[i:i + 6]) for i in range(0, len(PALETTE), 6)], float)


KEEP = {pk.stops_colour(sky_stops(art), y) for art in (False, True) for y in range(0, 34, 2)}      # sky steps kept exact


def inked(im):
    """The picture in its fixed colours: a kept colour stays, any other pixel takes the nearest of the palette."""
    exact = {tuple(rgb(c)): rgb(c) for c in KEEP}
    exact.update({tuple(rgb('#' + t[:6])): rgb('#' + t[7:]) for t in TIES.split()})
    cols, back = np.unique(im.reshape(-1, 3), axis=0, return_inverse=True)
    near = np.argmin(((cols[:, None, :] - INKS[None]) ** 2).sum(-1), axis=1)
    out = np.array([exact.get(tuple(int(v) for v in c), INKS[n]) for c, n in zip(cols, near)], float)
    return out[back.reshape(-1)].reshape(im.shape)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [inked(np.clip(frame_at(p, art), 0, 255).round()) for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'corner')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'afternoon': sky_stops(False)[:3]}, keep=KEEP)
    pk.finish(problems, code)
