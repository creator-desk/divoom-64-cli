"""Lake of Loons: a pair of loons and their big grey chick on a glassy lake at dawn, for the Minnesota series on a 64x64 LED panel.

The picture: the sun is still under the trees and the sky goes from soft blue to butter and apricot over them. Jack and white pines stand along the far shore in two ranks, their feet in a low bank of fog that lies on the water. The lake is like glass: rose and pearl far off, lake blue near us, in broad level bands with ragged ends, and a granite shelf with a little sedge in our corner. Two adult loons (black head, striped collar, checkered back, white breast, a straight heavy bill, a red eye) and one nearly grown chick (plain grey-brown above, white below, a paler bill) float on it.

The scale: the eye is about 1.4 m above the water, so one metre is (row - horizon) / 1.4 px. An adult loon, 0.8 m from bill to tail, is 13 to 14 px where the family swims; the open boat, about 4.8 m, is 14 px on its row far off, its two seated people 3 to 4 px above the rail.

The story, one a loop: one parent looks under the water, dives with a clean ring and comes up 8 px behind its place with a small silver fish; it swims forward to where it was, beside the chick, and gives the fish over; the chick lifts its bill and swallows. Meanwhile the far boat goes by, and the near side of its long low V comes slowly down the lake and lifts each bird by one pixel as it passes; both parents raise their heads and look. The boat's lap is 96 columns at 3 px a pose, 32 poses, so boat, ripple, fog and birds all end where they began. The other parent looks under the water while the first is down.

The face: the same birds, boat and ripple under more sky; nothing changes at columns 10 to 54 above row 28.

The ramps mn_loon to mn_rice and the helpers from beat to Tones are the series' own, as the opener has them; the mn_loons_* ramps are this lake's.
Helpers others may want: fog_at (fog as steps on the pines' and the lake's own ramps), ripple and lifted (a boat's V that rocks what it passes), LOON and CHICK, BOAT.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'loon-family-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Lake of Loons", "category": "nature",
        "description": "Two loons and their nearly grown grey chick float on a glassy Minnesota lake at dawn. One dives and brings up a small fish, while a fishing boat's ripple crosses the water below the misty pines. #minnesota #loon #pixelart"}
TEXT = ('#083426', '#6A1E0C')         # the series' dark pair, for pale skies

# The series' ramps, as the opener has them, then this lake's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # loon, gull, chickadee, black to white: blue black (0-1), slate (2-4), silver (5-6), white (8-10)
    'mn_loon': pk.make_ramp(['#080C20', '#1E2840', '#4A5870', '#94A2B4', '#DEE4E8', '#FFFEF6']),
    # grey-brown chick, squirrel grey, moth: ink (0-1), brown slate (2-3), grey brown (4-5), dove (6-7), pale (8-10)
    'mn_chick': pk.make_ramp(['#1E1E38', '#443E50', '#746A72', '#A89C98', '#D8CCBC', '#FFF6E6']),
    # white paint, boats, aprons: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mn_white': pk.make_ramp(['#4C68A4', '#8AA2CC', '#C4D0E2', '#EEEAE2', '#FFF8E8', '#FFFFFA']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'mn_skin': pk.make_ramp(['#381A2E', '#6E3C34', '#A66A46', '#D69A6A', '#F4C69C', '#FFEAD6']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'mn_hair': pk.make_ramp(['#0C0A20', '#26182E', '#4E3038', '#805444', '#B8865E', '#E8C294']),
    # the green canoe, green paint and green cloth: ink green (0-1), deep green (2-3), green (4-5), leaf green (6-7), sunlit (8-10)
    'mn_canoe': pk.make_ramp(['#0A2A34', '#0F5440', '#1E8A48', '#58BC54', '#B2E278', '#F4FCC8']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'mn_blue_cloth': pk.make_ramp(['#121C4C', '#25447E', '#4474AE', '#7CA8D4', '#BAD6EC', '#F8F8F2']),
    # orange life jackets and cloth: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'mn_orange_cloth': pk.make_ramp(['#481840', '#A4382E', '#F06A28', '#FF9E48', '#FFCC90', '#FFF2DA']),
    # canvas packs, tents, hats of straw: violet brown (0-1), brown (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'mn_canvas': pk.make_ramp(['#46345A', '#7E5E60', '#B8906A', '#E4C084', '#FBE4B0', '#FFFAE0']),
    # granite shelves, pink-grey: slate blue (0-1), mauve grey (2-3), grey (4-5), pink grey (6-7), warm pale (8-10)
    'mn_granite': pk.make_ramp(['#343C5E', '#5E6282', '#8E8A9C', '#BCACAC', '#E4CDBC', '#FFF2DE']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # wild rice: teal (0-1), reed green (2-3), green gold (4-5), straw gold (6-8), pale gold (9-10)
    'mn_rice': pk.make_ramp(['#1E4650', '#4A7044', '#8E9A40', '#CEB44C', '#F6D87C', '#FFF4C6']),
    # ---- this lake's own
    # a clear, pale dawn: soft blue (0-2), pearl blue (3-4), cream (5-6), butter (7-8), apricot light behind the trees (9-10)
    'mn_loons_sky': pk.make_ramp(['#5C94CE', '#86B2DC', '#B8D0DC', '#EEDFC8', '#FFD8A2', '#FFC48C']),
    # the same light in still water: deep lake blue (0-1), lake blue (2-3), pale blue (4-5), rose pearl (6-7), rose (8), cream (9-10)
    'mn_loons_lake': pk.make_ramp(['#12386A', '#235A96', '#5A8EC2', '#A2B2D4', '#E6BEC4', '#FFE2C6']),
    # pines in fog: blue pine (0-1), pine (2-3), sage haze (4-5), pearl haze (6-7), fog with the dawn in it (8-10)
    'mn_loons_pine': pk.make_ramp(['#0C3440', '#1C5048', '#4E7A7C', '#90A8B6', '#CCCCD4', '#F4E2D6']),
})
FINE = ('mn_loons_sky', 'mn_loons_lake', 'mn_loons_pine')          # ramps laid in quarter steps; the others in half steps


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

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


LAP = 96                      # columns from one passing of the boat to the next: 3 px a pose for 32 poses


# ---- the still lake

# pines by hand: white pines with level, uneven boughs on unlike sides, and slim spruces
TREES = {
    'old': ['....k......',
            '....kk.....',
            '...kkk.....',
            '...kkkkk...',
            '.kkkkk.....',
            '..kkkkk....',
            '....kkkkk..',
            '...kkkkkkk.',
            '.kkkkkk.k..',
            'kkkkkkk....',
            '...kkkkkk..',
            '....kkkkkkk',
            '.kkkkkkkk..',
            'kkkkkkkk...',
            '..kkkkkkk..',
            '...kkkkkkkk',
            '.kkkkkkkkk.',
            'kkkkkkkkk..',
            '.kkkkkkkkk.'],
    'lean': ['.....k...',
             '....kk...',
             '....kkk..',
             '..kkkk...',
             '....kkkk.',
             '....kkk..',
             '.kkkkk...',
             '..kkkkkk.',
             '....kkkkk',
             '...kkkk..',
             'kkkkkkkk.',
             '.kkkkkkkk',
             '..kkkkkk.'],
    'slim': ['..k..',
             '..k..',
             '..kk.',
             '.kk..',
             '..kk.',
             '.kkk.',
             '.kkkk',
             'kkkk.',
             '.kkk.',
             '.kkkk',
             'kkkkk',
             'kkkk.'],
    'low': ['...k...',
            '..kk...',
            '..kkk..',
            '.kkkkk.',
            '..kkkk.',
            'kkkkkk.',
            '.kkkkkk'],
}


def wood(T, trees, crest, foot, step):
    """One rank of pines: hand-drawn trees, each (kind, left edge, top row, flip), over a low mass under the hand-laid crest, down to the row `foot`."""
    top = np.interp(XX, *zip(*crest)) + 1.2 * (vn(XX, 0 * XX, 1.7, 5) - 0.5)
    on = (YY >= top) & (YY <= foot)
    for kind, x, y, flip in trees:
        rows = TREES[kind]
        for j in range(int(foot) - y + 1):
            row = rows[min(j, len(rows) - 1)]
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch == 'k' and 0 <= x + i < N and 0 <= y + j < N:
                    on[y + j, x + i] = True
    lit = np.zeros((N, N), bool)
    lit[1:, :] = on[1:, :] & ~on[:-1, :]
    T.put(on, 'mn_loons_pine', whole(step + 0.75 * lit + 0.5 * (vn(XX, YY * 1.6, 2.4, 8) > 0.64), 4))
    return on


def fog_at(P, x, p=0):
    """How thick the fog is, 0 .. 1, at each pixel: a low bank on the water with long soft swells along its top; it drifts 2 px and comes back once a loop."""
    x = x - 2.0 * np.round(math.sin(2 * math.pi * p / BEATS) * 2) / 2
    crest = P['fog'] + np.interp(x, *zip(*P['heads'])) + 1.6 * (vn(x, 0 * x, 4.5, 7) - 0.5)
    up = np.clip((YY - crest) / 5.5, 0, 1)                                 # thickens downward over 5 rows: no hard edge
    out = np.clip((P['water'] + 1.0 + 3.0 * vn(x, 0 * x, 6.0, 19) - YY) / 3.0, 0, 1)                     # and thins out raggedly over the lake
    wisp = 0.5 * (vn(x / 3.2, YY / 1.2, 2.6, 11) - 0.62)
    much = ease(up) * ease(out) + wisp * (up > 0.1) * (out > 0.1)
    for cx, cy, a, b, k in P['wisps']:                                     # thin wisps out on the water
        much = np.maximum(much, k * ease(1.3 - np.hypot((x - cx) / a, (YY - cy) / b) - 0.5 * vn(x / 4.0, YY, 2.2, 23)))
    return np.clip(much, 0, 1)


def lake(T, P, dy):
    """Glassy water: hand-set bands from cream and rose far off to lake blue near us with long ragged breaks, and the pines in it, darker and broken. dy: rows each place is shifted by the passing ripple."""
    h = P['water']
    y = YY + dy
    at = y + 2.6 * (vn(XX / 15.0, np.floor(YY) * 0.8, 1.0, 4) - 0.5) * np.clip((YY - h) / 7, 0.15, 1)
    s = np.interp(at, *zip(*P['rows']))
    n = vn(XX / 13.0, np.floor(y) * 1.1, 1.0, 15)
    s = s + 2.2 * np.exp(-((XX - P['glow'][0]) / 13.0) ** 2) * np.clip(1 - (y - h) / 13.0, 0, 1) * (vn(XX / 10.0, np.floor(y) * 0.9, 1.0, 33) > 0.45)          # the light behind the trees, in broken level pieces
    T.put(YY >= h, 'mn_loons_lake', whole(s + 0.5 * (n > 0.78) - 0.5 * (n < 0.2), 2))


def mirrored(T, P, on, dy):
    """The pines turned over in the lake: cooler and paler than the trees, below the fog's own image, in level pieces that shorten and part toward us."""
    h = P['water']
    for y in range(h, min(N, h + P['deep'])):
        for x in range(N):
            j = y - h + int(dy[y, x])
            src = h - 1 - P['low'] - j
            if src < 0:
                continue
            near = [on[src, min(max(x + d, 0), N - 1)] for d in (-1, 0, 1, 2)]
            if sum(near) >= 2 and float(vn(x / 8.0, j * 0.8, 1.0, 21)) > 0.15 + 0.5 * j / P['deep']:
                T.step[y, x] = max(1.5, T.step[y, x] - P['dim'])


def shelf(T, P):
    """Our own shore in one corner: a low granite shelf, its flat top pale in the dawn, a stepped blue-grey front, a few blades of sedge."""
    top = np.interp(XX, *zip(*P['shelf']), left=99)
    on = YY >= np.floor(top + 0.5)
    d = YY - np.floor(top + 0.5)
    n = vn(XX, YY * 1.5, 2.6, 3)
    T.put(on, 'mn_granite', whole(np.select([d < 1, d < 2.4 + (vn(XX, 0 * XX, 3.0, 9) > 0.5)], [6.4, 4.6], 2.4) - 0.9 * (n > 0.7) + 0.6 * (n < 0.2), 1))
    for x, y, tall, lean in P['sedge']:
        for j in range(tall):
            T.dot(x + math.floor(lean * (j / tall) ** 1.7 + 0.5), y - j, 'mn_rice', 1.4 + 3.4 * j / tall)


# ---- the boat and its ripple

# a small open fishing boat going right: R its rail, H hull, D hull in shade, m outboard motor; two people sitting: y/c hats, s skin, o life jacket, b blue jacket with a life jacket over it
BOAT = ['...yy....c....',
        '...ss....s....',
        '..ooo...ob....',
        'm.ooo...oob..R',
        'mRRRRRRRRRRRRR',
        '.HHHHHHHHHHHH.',
        '..DDDDDDDDDD..']
BOAT_INKS = dict(y=('mn_canvas', 6.6), c=('mn_blue_cloth', 2.4), s=('mn_skin', 5.6), o=('mn_orange_cloth', 3.4), b=('mn_blue_cloth', 3.6), R=('mn_white', 7.0), H=('mn_canoe', 2.6), D=('mn_canoe', 1.2), m=('mn_iron', 2.4))
ROD = ((1, 4), (0, 5), (-1, 6), (-2, 7), (-3, 8), (-4, 9))          # (columns, rows up from the hull's lowest row) from the hand back over the stern


def boat_x(P, p):
    """The boat's stern column at the pose p."""
    return (P['boat'][0] + 3 * p + 20) % LAP - 20


def boat(T, P, p):
    x, foot = boat_x(P, p), P['boat'][1]
    if not -8 <= x <= 61:                                                   # never the rod or the bow alone at the panel's edge
        return
    glass = T.index('mn_loons_lake')
    for c in range(1, 13):                                                 # its image, two broken rows
        for r in (1, 2):
            if 0 <= x + c < N and (r == 1 or c % 5 in (1, 2, 3)) and T.name[foot + r, x + c] == glass:
                T.dot(x + c, foot + r, 'mn_loons_lake', 3.0 + 1.5 * (r - 1))
    for c, r in ROD:
        T.dot(x + c, foot - r, 'mn_iron', 4.0)
    T.sprite(BOAT, x, foot, BOAT_INKS)


def arm(age):
    """Rows the near side of the ripple has come toward us, `age` poses after the boat went by: slow far off, quicker near us, as seen from low over the water."""
    return 1.0 + 0.33 * age + 0.021 * age ** 2


def ripple(P, p):
    """The long low V behind the boat: (steps added, rows the picture in the water slips) at each pixel. Near side: a pale crest one row deep with a darker row before it; far side: a short faint line toward the fog."""
    x0, y0 = boat_x(P, p) + 1, P['boat'][1]
    up, dy = np.zeros((N, N)), np.zeros((N, N))
    rows = [y0 + math.floor(arm(((x0 - x) % LAP) / 3.0) + 0.5) for x in range(-1, N + 1)]
    for x in range(N):
        age = ((x0 - x) % LAP) / 3.0
        near, far = rows[x + 1], y0 - math.floor(0.12 * age + 0.5)
        much = float(ease(min(1, age / 1.5)) * ease((29.0 - age) / 9.0))
        crest = {near} | {r for r in (rows[x], rows[x + 2]) if abs(r - near) == 1 and x % 2}          # pieces overlap by a pixel where the line steps
        for y in crest:
            if 0 <= y < N and much > 0.05:
                up[y, x] = 1.5 * much
        for y in (min(crest) - 1, min(crest) - 2):
            if 0 <= y < N and much > 0.05:
                up[y, x] = -0.75 * much
        for y in range(near - 3, near + 1):
            if 0 <= y < N and much > 0.3:
                dy[y, x] = 1
        if age < 10:
            up[far, x] += 0.8 * float(ease((10 - age) / 6.0))
    return up, dy


def lifted(P, p, x, y):
    """1 while the ripple's crest is under a bird whose middle is at the column x and whose waterline is on the row y, else 0."""
    age = ((boat_x(P, p) + 1 - x) % LAP) / 3.0
    return int(age < 28 and -1.0 <= P['boat'][1] + arm(age) - y <= 1.2)


# ---- the loons

# adults: k black, K black with a little sky in it, e red eye, B bill, w white, v white in shade, c white checks, d dark back, i collar stripe, S silver fish
LOON = {
    'rest': ['........kkk...',
             '.......kkekBBB',
             '.......kkkkB..',
             '.......iKik...',
             '..KKKK.kkkv...',
             '..dcdcKkkkww..',
             'Kdcdcdcdcwwww.',
             '.dddddddddvw..'],
    'alert': ['........kkk...',
              '.......kkekBBB',
              '.......kkkkB..',
              '........kk....',
              '.......iKik...',
              '..KKKK.kkkv...',
              '..dcdcKkkkww..',
              'Kdcdcdcdcwwww.',
              '.dddddddddvw..'],
    'peer': ['.........kkk..',
             '........kkekk.',
             '..KKKK.iKikBB.',
             '..dcdcKkkkw.BB',
             'Kdcdcdcdcwww.B',
             '.dddddddddvw..'],
    'dive': ['.......kkkk...',
             '..KKKKkkkiKk..',
             '.KdcdcKkkkik..',
             'Kdcdcdcdcwwkek',
             '.dddddddddvwkB'],
    'tail': ['..KKK.........',
             '.KdddKK.......',
             '...KdcdcKK....',
             '.....dddcddd..'],
    'up': ['........kkk...',
           '.......kkekBBB',
           '.......kkkkB..',
           '.......iKik...',
           '.....KKkkkv...',
           '...KKKKkkkkww.'],
    'give': ['.........kkk..',
             '........kkekBB',
             '........kkkkB.',
             '..KKKK.kiKi...',
             '..dcdcKkkkkw..',
             'Kdcdcdcdcwwww.',
             '.dddddddddvw..'],
}
LOON_INKS = dict(k=('mn_loon', 0.6), K=('mn_loon', 2.0), d=('mn_loon', 1.2), c=('mn_loon', 8.4), w=('mn_loon', 9.4), v=('mn_loon', 6.6), i=('mn_loon', 8.0), e=('mn_red_cloth', 4.6), B=('mn_loon', 3.4), S=('mn_white', 5.0), s=('mn_white', 3.4))

# the chick: h grey-brown head, H its lit crown, t pale throat, n eye, b pale bill, o back, O lit feather edges, w white below, v that white in shade
CHICK = {
    'rest': ['.......hhh..',
             '......hhnbbb',
             '......Hhtt..',
             '......Hht...',
             '..OOOOohtw..',
             'OooOooOowww.',
             '.oooooooovw.'],
    'reach': ['........hhh.',
              '.......hhnbb',
              '.......Hhtt.',
              '..OOOOohtw..',
              'OooOooOowww.',
              '.oooooooovw.'],
    'gulp': ['..........b.',
             '.......hhb..',
             '......hhnt..',
             '......Hhtt..',
             '......Hht...',
             '..OOOOohtw..',
             'OooOooOowww.',
             '.oooooooovw.'],
}
CHICK_INKS = dict(h=('mn_chick', 3.4), H=('mn_chick', 4.4), n=('mn_chick', 0.2), t=('mn_chick', 8.0), b=('mn_chick', 6.8), o=('mn_chick', 3.4), O=('mn_chick', 4.8), w=('mn_chick', 9.4), v=('mn_chick', 7.2))


def image(T, rows, x, foot, flip, slip, pale='wvtc'):
    """A bird's image in the water: four rows turned over, darker and bluer than the bird, cut into unlike level pieces; slip: columns the pieces are out of line while the ripple passes."""
    glass = T.index('mn_loons_lake')
    for j, cut in ((0, ()), (1, (2, 7)), (2, (0, 1, 5, 6, 10)), (3, (0, 1, 2, 3, 6, 7, 11, 12, 13)), (4, (0, 1, 2, 3, 4, 5, 6, 7, 10, 11, 12, 13))):
        if j >= len(rows):
            break
        row = rows[-1 - j]
        for i, ch in enumerate(row[::-1] if flip else row):
            c, y = x + i + (slip if j % 2 else 0), foot + 1 + j
            if ch != '.' and i not in cut and 0 <= c < N and y < N and T.name[y, c] == glass:
                T.dot(c, y, 'mn_loons_lake', (T.step[y, c] + 1.5 - 0.3 * j) if ch in pale else max(0.5, T.step[y, c] - 2.5 + 0.4 * j))


def bird(T, table, inks, kind, x, foot, flip=False, slip=0, fish=None):
    rows = table[kind]
    image(T, rows, x, foot, flip, slip)
    T.sprite(rows, x, foot, inks, flip=flip)
    for c, r, ch in fish or ():
        T.dot(x + (len(rows[0]) - 1 - c if flip else c), foot - r, LOON_INKS[ch][0], LOON_INKS[ch][1])


def rings(T, x, foot, t):
    """What a dive leaves on the water: two open level arcs, the near one longer and brighter, that spread and fade over 9 poses."""
    if not 0 <= t < 9:
        return
    half, glass = 3.0 + 1.1 * t, T.index('mn_loons_lake')
    for side, reach, much in ((1, 0.80, 2.4), (-1, 0.62, 1.6)):
        for c in range(-int(half * reach), int(half * reach) + 1):
            r = math.floor(side * 0.30 * half * math.sqrt(max(0, 1 - (c / half) ** 2)) + 0.5)
            y, cc = foot + r, math.floor(x + c + 0.5)
            if 0 <= cc < N and 0 <= y < N and T.name[y, cc] == glass:
                T.dot(cc, y, 'mn_loons_lake', T.step[y, cc] + much * (1 - t / 9.0) + 0.4)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.5), (6, 1.75), (11, 4.0), (16, 6.5), (21, 8.5)], glow=(40, 18, 18, 1.5), water=27, fog=18.5,
        heads=((0, 0.5), (7, -1.0), (15, 1.5), (23, 0.0), (33, -0.8), (40, 0.6), (48, 2.0), (56, -0.5), (63, -1.5)),
        wisps=((6, 33, 13, 2.2, 0.7), (56, 35, 12, 2.0, 0.6)),
        far=((('lean', 1, 10, 0), ('slim', 12, 12, 0), ('low', 18, 14, 1), ('slim', 40, 10, 0), ('lean', 33, 12, 1), ('low', 55, 14, 0), ('slim', 59, 11, 1)), ((0, 16), (12, 17), (26, 18), (44, 16.6), (63, 16)), 4.0),
        near=((('old', 4, 4, 0), ('slim', 0, 11, 0), ('lean', 13, 9, 1), ('low', 22, 15, 0), ('slim', 47, 12, 0), ('old', 51, 6, 1), ('low', 43, 16, 1), ('slim', 60, 13, 0)), ((0, 17), (12, 18.6), (24, 20), (36, 21), (46, 19.6), (63, 18)), 1.75),
        rows=[(27, 6.75), (30, 6.5), (33, 5.75), (36, 5.0), (40, 4.0), (46, 3.0), (53, 2.0), (63, 1.0)], deep=10, low=6, dim=1.5,
        boat=(22, 31), a=(7, 52), chick=(24, 50), b=(44, 44),
        shelf=((45, 63), (48, 60.6), (54, 59), (58, 57), (63, 56)), sedge=((60, 57, 7, 2), (62, 56, 9, -2), (57, 58, 5, -2), (59, 57, 4, 1))),
    False: dict(
        sky=[(0, 0.5), (3, 1.25), (12, 1.75), (18, 2.5), (24, 4.5), (29, 7.0), (33, 8.5)], glow=(38, 31, 18, 1.5), water=37, fog=30.0,
        heads=((0, 0.5), (7, -1.0), (15, 1.0), (23, 0.0), (33, -0.8), (40, 0.4), (48, 1.4), (56, -0.5), (63, -1.5)),
        wisps=((6, 43, 12, 1.8, 0.7), (56, 44.5, 11, 1.6, 0.5)),
        far=((('lean', 5, 19, 0), ('slim', 10, 21, 0), ('low', 14, 26, 1), ('low', 40, 27, 0), ('low', 30, 28, 1), ('lean', 50, 23, 0)), ((0, 26), (12, 29), (26, 30), (44, 29), (63, 27)), 4.0),
        near=((('old', 0, 13, 0), ('slim', 9, 25, 0), ('low', 20, 28, 0), ('low', 46, 27, 1), ('old', 54, 18, 1), ('slim', 51, 27, 0)), ((0, 27), (12, 29.4), (24, 31), (36, 31.6), (46, 30.6), (63, 28)), 1.75),
        rows=[(37, 6.75), (40, 6.0), (43, 5.0), (47, 3.75), (52, 2.75), (58, 1.75), (63, 1.0)], deep=8, low=5, dim=1.5,
        boat=(22, 40), a=(7, 60), chick=(24, 58), b=(44, 52),
        shelf=((50, 63), (54, 61.6), (58, 60), (63, 59)), sedge=((60, 60, 6, 2), (62, 59, 7, -2), (57, 61, 4, -2))),
}

# the story in 32 poses. The diver: (first pose, what it does, columns behind its place)
DIVER = ((0, 'rest', 0), (3, 'peer', 0), (5, 'dive', 1), (6, 'tail', 3), (7, None, 0), (12, 'up', -8), (13, 'fish', -8), (14, 'fish', -6), (15, 'fish', -4), (16, 'fish', -2), (17, 'fish', 0), (18, 'give', 0), (20, 'rest', 0), (23, 'alert', 0), (29, 'rest', 0))
YOUNG = ((0, 'rest'), (12, 'reach'), (19, 'fish'), (20, 'gulp'), (22, 'rest'))
OTHER = ((0, 'rest'), (2, 'alert'), (7, 'rest'), (8, 'peer'), (11, 'rest'), (24, 'alert'), (30, 'rest'))


def now(table, p):
    return [v for v in table if v[0] <= p][-1][1:]

_STILL = {}


def scene(art, p=0, only=None):
    P = PLAN[art]
    T = Tones()
    s = np.interp(YY, *zip(*P['sky']))
    gx, gy, reach, much = P['glow']
    s = s + much * np.exp(-((XX - gx) / reach) ** 2 - ((YY - gy) / 9.0) ** 2)
    T.put(YY < N, 'mn_loons_sky', whole(np.clip(s, 0, 10), 4))
    trees = wood(T, *P['far'][:2], P['water'] - 1, P['far'][2])
    trees |= wood(T, *P['near'][:2], P['water'] - 1, P['near'][2])
    if (art, 'sky') not in _STILL:                                         # the open sky, reached from the top; gaps closed in by trees are filled, or they are eyes
        free = np.zeros((N, N), bool)
        free[0] = True
        for _ in range(3 * N):
            q = np.pad(free, 1)
            free = free | ~trees & (q[:-2, 1:-1] | q[2:, 1:-1] | q[1:-1, :-2] | q[1:-1, 2:])
        _STILL[art, 'sky'] = free
    T.put(~_STILL[art, 'sky'] & ~trees & (YY < P['water']), 'mn_loons_pine', 2.75)
    trees |= ~_STILL[art, 'sky'] & (YY < P['water'])
    up, dy = ripple(P, p)
    lake(T, P, dy)
    mirrored(T, P, trees, dy)
    fog = whole(fog_at(P, XX, p), 12)
    pine = T.name == T.index('mn_loons_pine')
    T.step = np.where(pine, T.step + fog * (9.0 - T.step), T.step)
    wet = T.name == T.index('mn_loons_lake')
    T.step = np.where(wet, np.clip(T.step + fog * (8.0 - T.step) + up, 0, 10), T.step)
    boat(T, P, p)
    shelf(T, P)
    # the family, far ones first
    x, foot = P['b']
    kind, = now(OTHER, p)
    lift = lifted(P, p, x + 6, foot)
    bird(T, LOON, LOON_INKS, kind, x, foot - lift, True, lift)
    x, foot = P['chick']
    kind, = now(YOUNG, p)
    lift = lifted(P, p, x + 6, foot)
    bird(T, CHICK, CHICK_INKS, 'reach' if kind == 'fish' else kind, x, foot - lift, True, lift, fish=((12, 4, 'S'), (12, 3, 'S'), (11, 2, 's'), (13, 2, 's')) if kind == 'fish' else None)
    x, foot = P['a']
    kind, dx = now(DIVER, p)
    lift = lifted(P, p, x + 6, foot)
    rings(T, x + 8, foot, p - 6)
    rings(T, x - 2, foot, p - 12)
    if kind:
        fish = {'fish': ((14, 5, 'S'), (14, 4, 'S'), (13, 3, 's'), (15, 3, 's')), 'give': ((14, 5, 'S'), (15, 5, 'S'), (16, 4, 's'), (16, 6, 's')) if p < 19 else None}.get(kind)
        bird(T, LOON, LOON_INKS, 'rest' if kind == 'fish' else kind, x + dx, foot - lift, False, lift, fish=fish)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(beat(k), art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'loons')


if __name__ == '__main__':
    skies = {'dawn': [(y, pk.shade('mn_loons_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
