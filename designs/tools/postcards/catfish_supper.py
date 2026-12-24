"""catfish-supper: a fish shack on stilts over a Delta oxbow at dusk, supper coming out of the fryer, and a great blue heron that is only looking; Arkansas, on a 64x64 LED panel.

The picture. Seen from the lake. A small board shack with a tin roof stands on stilts, its wide hatch glowing amber. A cook in a cap and apron lifts a wire basket of catfish fillets out of
the fryer. On the plank deck, under a short string of bulbs, a child and a white-haired elder sit at a table with a basket of fish and a basket of hushpuppies, both lined with paper. Near us, on a
broken cypress stump, a heron as tall as they are watches the food. Bare cypress stand in the water on spreading feet. The sky goes from violet blue down to rose and copper, and the still water holds it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The basket hangs over the fryer, moves across and tips into one lined with paper. The empty basket goes back into the oil
and the next pieces, pale with cornmeal, follow; steam rolls out under the eave. The heron stretches, takes a step and leans in at the deck's end post; the child looks round at it; it pulls in its neck,
turns its head and studies the lake, then looks back. The cook hands the full basket on inside, out of sight past the hatch's edge, and sets down a fresh one lined with paper. The elder eats a hushpuppy.

The loop closes without a jump: the new batch is up and hanging where the old one hung by pose 29, the lined basket is a fresh empty one, the heron has gone back to its place and its stare by pose 27,
and ripples and steam move by whole waves. The table's own baskets stay full; one hushpuppy does not show.

The face. Plain dusk sky holds the clock, nothing changes at columns 10-54 above row 28, and the roof is lower so that the hatch, the people, the food and the heron lie whole below it. The steam bends out
to the right-hand edge.

Scale. At the deck a metre is about 9 px: people are 15-16 rows from cap to deck, the deck stands 1 m clear. The heron (1.1 m) is at half that distance, 23 rows. Food and baskets are drawn at about three times
their size, or they would be 2 px wide: each fillet is a slanted taper with a pale upper edge, a dark lower one and a tail fan, each hushpuppy a ball of 3x3.

Set here: the ar_catfish_* ramps, `trunk` (a bald cypress with a fluted foot), `lake`, `shack`, `kitchen` (the cook's round), `steam`, `HERON` (six poses, 24 rows), `COOK`, `FISH`, `PUPS`, `WIRE`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'catfish-supper'
FRAMES, SPEED = 48, 200
META = {"title": "Catfish Supper", "category": "creative",
        "description": "Dusk on a Delta lake: a small fish shack on stilts, catfish and hushpuppies coming golden out of the fryer, supper on the deck, and a great blue heron "
                       "that is only looking. #arkansas #supper #pixelart"}
# the series' light text pair
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    'ar_dusk': pk.make_ramp(['#17193A', '#2A2C56', '#484674', '#7C5E86', '#CE7C78', '#FBB888']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_stain': pk.make_ramp(['#1A1824', '#36303A', '#64463C', '#966240', '#C49260', '#EACA98']),
    'ar_steam': pk.make_ramp(['#3E4868', '#6A7694', '#9CA4B4', '#CEC8C2', '#F2DEBC', '#FFF6E2']),
    'ar_wood': pk.make_ramp(['#1A1622', '#382C32', '#5E4A40', '#8C6E50', '#BE9C6E', '#ECD4A2']),
    'ar_maple': pk.make_ramp(['#3A2028', '#743E2A', '#B06C34', '#DEA050', '#F6CE84', '#FFF0C8']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_heron': pk.make_ramp(['#161C2C', '#303C50', '#526274', '#7E8E9A', '#B2BCBC', '#EAE6D6']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'ar_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    # ---- set here
    # weathered boards, once painted: night violet, slate, silver green, pale straw
    'ar_catfish_board': pk.make_ramp(['#1A1B2E', '#2E3448', '#4A5864', '#728480', '#A8AE98', '#E2DAB8']),
    # the tin roof under the last of the sky: violet blue, mauve, rose, peach
    'ar_catfish_tin': pk.make_ramp(['#20203A', '#3A3A5E', '#625C80', '#96809C', '#D4A2A4', '#FBD2B6']),
    # the oxbow, holding the sky: ink, violet blue, mauve, dull rose, copper, pale copper
    'ar_catfish_lake': pk.make_ramp(['#12142E', '#24284E', '#443F68', '#7C5678', '#C6746C', '#F6AE80']),
    # far woods and far cypress in the dusk: plum to mauve
    'ar_catfish_far': pk.make_ramp(['#1E1C38', '#34294C', '#543A5E', '#7E5270', '#AC6C78', '#D88E80']),
})
FINE = ('ar_dusk', 'ar_catfish_lake', 'ar_steam')        # quarter steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the evening, the lake and the cypress

def dusk(P, row):
    """The sky's step at a row: violet blue overhead, rose and copper at the lake's far edge."""
    return np.interp(row, [r for r, _ in P['sky']], [s for _, s in P['sky']])


def trunk(T, x, top, foot, w, flare, ramp, step, seed, lean=0.0):
    """A bald cypress in winter: a plain tapering trunk that spreads into a broad fluted foot at the water."""
    h = foot - top
    up = np.clip((foot - YY) / h, 0, 1)
    half = w * (1 - 0.6 * up) + flare * np.exp(-(foot - YY) / max(2.0, 0.55 * flare + 1.5))
    c = x + lean * up ** 1.4
    s = (XX - c) / np.maximum(half, 0.4)
    on = (np.abs(XX - c) <= np.maximum(half, 0.45)) & (YY >= top) & (YY <= foot)
    flute = np.where(half > 2.0, 0.8 * np.sin(s * 5.2 + seed), 0)
    T.put(on, ramp, whole(step + (1.5 * s if w > 0.8 else 0) + flute, 2))


def limbs(T, lines, ramp, step):
    """Bare limbs: each a list of (x, row) corners, a pixel wide."""
    for k, pts in enumerate(lines):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for x, y in pk.line(x0, y0, x1, y1):
                T.dot(x, y, ramp, step + 0.4 * (k % 2))


def backdrop(P):
    """Sky, far woods and every cypress that stands in the water."""
    T = Tones()
    drift = 0.35 * (vn(XX * 0.35, YY * 1.7, 7.0, 3) - 0.5) * np.clip((YY - P['calm']) / 6.0, 0, 1)
    T.put(YY < N, 'ar_dusk', whole(dusk(P, YY) + drift, 4))
    h = P['horizon']
    woods = h - np.round(curve(P['woods'], XX) + 0.8 * (vn(XX, XX * 0, 2.2, 8) - 0.5))
    T.put((YY >= woods) & (YY <= h), 'ar_catfish_far', whole(3.4 - 0.5 * (h - YY) + 0.8 * vn(XX, YY, 2.0, 4), 2))
    for x, top, w, flare, st in P['far']:
        trunk(T, x, top, h, w, flare, 'ar_dusk', st, x)
    limbs(T, P['far_limbs'], 'ar_dusk', 3.8)
    for x, top, foot, w, flare, lean in P['near']:
        trunk(T, x, top, foot, w, flare, 'ar_bark', 2.4, 1.0, lean)
    limbs(T, P['near_limbs'], 'ar_bark', 1.8)
    return T


def lake(out, P, p):
    """The still oxbow: it holds the sky and the woods upside down, deepening to violet toward us, with a few slow level ripples."""
    h = P['horizon']
    j = YY - h
    src = np.clip(h - j * 0.86, 0, N - 1)
    sky = dusk(P, src)
    d = 0.7 * (vn(XX * 0.30 + 11, np.floor(YY) * 1.3, 2.6, 21) - 0.5)
    T = Tones()
    T.put(j > 0, 'ar_catfish_lake', whole(np.clip(sky - 0.3 - 0.05 * j + d, 0, 9.6), 4))
    im = np.zeros((N, N, 3))
    T.lay(im)
    # what stands in the water, in the water
    for x, top, foot, w, flare, lean in P['near']:
        if foot < h:
            continue
        q = YY - foot
        half = w + flare * np.exp(-q / max(2.0, 0.55 * flare + 1.5))
        wob = np.round(0.9 * np.sin(2 * np.pi * (np.floor(YY / 2) / 3.7 - p / BEATS)) * np.clip(q / 5, 0, 1))
        a = np.where((q > 0) & (np.abs(XX - x - wob) <= half), np.clip(0.62 - 0.035 * q, 0, 1) * np.where(YY % 3 == 2, 0.45, 1), 0)[..., None]
        im = im * (1 - a) + colours('ar_catfish_lake', np.array(1.4)) * a
    m = (j > 0) & (j <= 2)
    im[m] = im[m] * 0.45 + colours('ar_catfish_far', np.array(3.2)) * 0.55
    # slow glints that lie level and slide a little, broken where a stilt and its shade stand
    posts = [(s + i, foot) for s, foot in P['stilts'] for i in (-1, 0, 1, 2)] + [(s + i, foot) for s, foot in P['back_stilts'] for i in (-1, 0, 1)]
    for x, r, n, a, s, ramp, st in [(*q, 'ar_catfish_lake', 9.2) for q in P['ripples']] + [(*q, 'ar_lamp', 5.4) for q in P['glow']]:
        x0 = x + 0.8 * np.sin(2 * np.pi * (p / BEATS + s))
        for i in range(n + 1):
            c = int(np.floor(x0)) + i
            cover = 1.0 if 0 < i < n else (1 - (x0 % 1) if i == 0 else x0 % 1)
            if 0 <= c < N and 0 <= r < N and not any(c == q and r <= foot + 1 for q, foot in posts):
                im[r, c] = im[r, c] * (1 - a * cover) + colours(ramp, np.array(st)) * a * cover
    on = j > 0
    out[on] = im[on]


# ---- the shack, its deck and its stilts

def box(T, x0, y0, x1, y1, ramp, step):
    T.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), ramp, step)


def stilts(T, P):
    """Posts under the deck: the back row dim, the front row broad, uneven gaps, no braces."""
    d = P['deck']
    for x, foot in P['back_stilts']:
        box(T, x, d + 1, x, foot, 'ar_wood', 1.4)
    for x, foot in P['stilts']:
        box(T, x, d + 1, x, foot, 'ar_wood', 3.6)
        box(T, x + 1, d + 1, x + 1, foot, 'ar_wood', 2.0)
        box(T, x, foot - 1, x + 1, foot, 'ar_wood', 1.0)


def shack(T, P):
    d, x0 = P['deck'], P['wall']
    top, sill = P['hatch']
    eave = P['eave']
    # boards, laid level, each its own worn tone
    row = np.floor((YY - eave) / 3)
    worn = vn(XX * 0.35 + row * 9.1, row * 3.0, 3.0, 14)
    seam = (YY - eave) % 3 == 0
    T.put((XX >= x0) & (YY >= eave) & (YY <= d - 2), 'ar_catfish_board', whole(3.3 + 1.7 * worn - 1.2 * seam, 2))
    T.put((XX == x0) & (YY >= eave) & (YY <= d - 2), 'ar_catfish_board', 5.6)
    # the hatch: amber wall inside, a shelf at the back, a deep sill
    hx0, hx1 = P['hatch_x']
    inside = (XX >= hx0) & (XX <= hx1) & (YY >= top) & (YY < sill)
    glow = 1 - np.hypot((XX - 48) / 17.0, (YY - top - 3) / 15.0)
    T.put(inside, 'ar_lamp', whole(5.7 + 2.3 * np.clip(glow, 0, 1), 2))
    T.put(inside & (YY == top), 'ar_lamp', 3.4)
    box(T, hx0 - 1, top - 1, hx1 + 1, top - 1, 'ar_wood', 6.0)
    box(T, hx0 - 1, top, hx0 - 1, sill - 1, 'ar_wood', 6.4)
    # what the light finds on the boards
    near = np.clip(1 - np.abs(YY - sill - 2) / 5.0, 0, 1) * (XX >= x0) * (YY > sill)
    T.lift(near > 0, whole(1.3 * near, 2))
    # the tin roof
    on = poly(P['roof'])
    rib = np.mod(XX - 0.32 * (eave - YY), 3.0) < 1.0
    panel = np.floor((XX - 0.32 * (eave - YY)) / 3.0)
    rust = _hash(panel, 0, 31) * 0.55 + 0.5 * (YY - min(r for _, r in P['roof'])) / 12.0 * (_hash(panel, 1, 7) > 0.45) + 0.2 * vn(XX * 0.9, YY, 2.0, 5)
    up = (eave - YY) / max(1.0, eave - min(r for _, r in P['roof']))
    T.put(on, 'ar_catfish_tin', whole(3.4 + 2.2 * up + 1.0 * rib - 0.4, 2))
    m = on & (rust > 0.72) & (XX > 38)
    T.put(m, 'ar_stain', whole(3.6 + 1.2 * up + 0.8 * rib, 2))
    lo = on & ~shifted(on, 0, -1)
    T.put(lo, 'ar_catfish_tin', 7.4)
    T.lift((XX >= x0) & (YY == eave + 0) & ~on, -1.4)


def counter(T, P):
    top, sill = P['hatch']
    hx0, hx1 = P['hatch_x']
    box(T, hx0 - 2, sill, hx1 + 1, sill, 'ar_wood', 8.4)
    box(T, hx0 - 2, sill + 1, hx1 + 1, sill + 1, 'ar_wood', 4.0)


def deck(T, P):
    d, x0 = P['deck'], P['deck_x']
    seam = np.mod(XX + 0.9 * (YY - d) * (XX - 34) / 12.0, 5.0) < 1.0
    lit = np.clip(1 - np.abs(XX - 48) / 26.0, 0, 1)
    for r, a in ((d - 2, 4.4), (d - 1, 5.0), (d, 5.4)):
        T.put((YY == r) & (XX >= x0 + (d - r)), 'ar_wood', whole(a + 1.7 * lit - 0.9 * seam, 2))
    T.put((YY == d + 1) & (XX >= x0), 'ar_wood', 2.4)


def rail(T, P):
    """One rail behind the table, from the end post to the shack; it stops against the post."""
    d, x0 = P['deck'], P['deck_x']
    r = d - 8
    box(T, x0 + 3, r, P['wall'] - 1, r, 'ar_wood', 4.6)
    for x in P['balusters']:
        box(T, x, r + 1, x, d - 3, 'ar_wood', 3.0)
    top = P['post']
    box(T, x0 + 1, top, x0 + 1, d - 2, 'ar_wood', 5.0)
    box(T, x0 + 2, top, x0 + 2, d - 2, 'ar_wood', 3.0)


def bulbs(T, P):
    x0, y0, x1, y1, sag = P['string']
    for x in range(x0, x1 + 1):
        t = (x - x0) / (x1 - x0)
        T.dot(x, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t), 'ar_iron', 1.6)
    for x in P['bulbs']:
        t = (x + 0.5 - x0) / (x1 - x0)
        y = int(round(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t))) + 1
        for i in (0, 1):
            T.dot(x + i, y, 'ar_lamp', 8.4)
            T.dot(x + i, y + 1, 'ar_lamp', 7.2)


# ---- supper

# P F d a golden cornmeal crust from its pale upper edge to its dark lower one, t a tail fan; O o u q a hushpuppy: highlight, crust, underside, soft corner
FOOD = dict(P=('ar_maple', 7.3), F=('ar_maple', 5.9), d=('ar_maple', 2.4), t=('ar_maple', 4.6), O=('ar_lamp', 6.9), o=('ar_lamp', 5.0), u=('ar_lamp', 2.2), q=('ar_lamp', 4.0),
            w=('ar_white', 9.0), W=('ar_white', 6.6), r=('ar_cloth_red', 4.4), R=('ar_cloth_red', 3.2),
            x=('ar_iron', 4.4), X=('ar_iron', 7.6), i=('ar_iron', 2.8))
# fillets lying at a slant, tail fans outward, white paper round each; round hushpuppies in a basket of their own
FISH = ['......wPPPw.t',
        '.t.PPwPFFFPtt',
        'wttFFPwdddwwt',
        'wwtddFFPwwwww',
        '.rRrrRrrRrrR.',
        '..RRRRRRRRR..']
PUPS = ['...qOq...',
        '.wwOooww.',
        'qOwwuwwOq',
        'OoowwwOoo',
        'quqwwwquq',
        '.rRrRrRr.']
# at the hatch only fillets, edged dark to part them from the amber wall
FULL = ['...dddd.t',
        '..dPPPFtt',
        't.wddddwt',
        'ttPPPdwww',
        'wddFFFPdw',
        '.rRrrRrr.']
SOME = ['.........',
        '.........',
        't.PPPw...',
        'ttPFFFPww',
        'twwdddwWw',
        '.rRrrRrr.']
EMPTY = ['.........',
         '.........',
         '.........',
         'Ww.....wW',
         '.wWwwwWw.',
         '.rRrrRrr.']


def supper(T, P):
    """The deck's table with a two full baskets."""
    d = P['deck']
    x0, x1 = P['table']
    r = d - 6
    seam = np.mod(XX + 2, 6) < 1
    box(T, x0, d - 2, x1, d - 1, 'ar_wood', 2.4)
    box(T, x0 + 1, r, x1, r, 'ar_wood', 7.0)
    T.put((YY > r) & (YY <= r + 2) & (XX >= x0) & (XX <= x1), 'ar_wood', whole(8.0 - 0.8 * seam, 2))
    box(T, x0, r + 3, x1, r + 3, 'ar_wood', 5.4)
    for x in (x0 + 1, x1 - 2):
        box(T, x, r + 4, x + 1, d, 'ar_wood', 5.0)


# ---- the people

HEAD = ['.hhhh.',
        'hHhhhh',
        'LLLShh',
        'LeSSsh',
        'LSSSs.',
        '.mSs..']
SIT = ['..tt..',
       '.JJjd.',
       'JJjjjd',
       'GJjjjd',
       '.Jjjjd']


def ink(skin, hair, cloth, trim, hr='ar_hair'):
    c, n = cloth
    return dict(h=(hr, hair), H=(hr, hair + 1.4), L=('ar_skin', skin + 1.1), S=('ar_skin', skin), s=('ar_skin', skin - 1.1), e=('ar_hair', 0.0), m=('ar_skin', max(0.8, skin - 1.8)),
                G=('ar_skin', skin + 0.6), J=(c, n + 1.3), j=(c, n), d=(c, n - 1.6), t=trim)


CHILD = ink(6.4, 2.0, ('ar_denim', 6.6), ('ar_cloth_red', 5.0))
ELDER = ink(4.2, 6.0, ('ar_cloth_plum', 3.6), ('ar_white', 7.0), 'ar_white')
COOK_INK = dict(ink(2.8, 0.6, ('ar_cloth_teal', 3.6), ('ar_white', 8.0)), a=('ar_white', 8.4), A=('ar_white', 6.0), c=('ar_cloth_red', 5.4), C=('ar_cloth_red', 6.6), b=('ar_cloth_red', 3.4))
COOK = ['..cCcc.',
        '.cCcccc',
        'bbbbbhh',
        '.LLSShh',
        '.LeSSsh',
        '.LSSSs.',
        '..mSs..',
        '..ttjj.',
        '.aajjjd',
        '.aaAjjd',
        '.aaAjjd',
        '.aaAjjd',
        '.aaAjjd']


REACH = {20: 1, 21: 2, 22: 2, 23: 2, 24: 1}               # the elder's hand: 1 at the hushpuppies, 2 at the mouth


def diners(T, P, p):
    """The child and the elder at the table; the child looks round at the heron while it leans in, the elder takes a hushpuppy."""
    r = P['deck'] - 8
    turned = 12 <= p <= 17
    T.sprite(SIT, 19, r + 1, CHILD, flip=True)
    T.sprite(HEAD, 19, r - 4, CHILD, flip=not turned)
    T.sprite(SIT, 33, r, dict(ELDER, G=ELDER['J']))
    if not REACH.get(p):                                     # the elder's hand on the table between the baskets, the elbow behind the nearer one
        T.dot(32, r - 1, 'ar_cloth_plum', 4.8)
        T.dot(31, r - 1, 'ar_skin', 5.0)
        T.dot(31, r, 'ar_skin', 4.2)
    T.sprite(HEAD, 33, r - 5, ELDER)
    for x in (23, 24):                                       # the child's hands over the basket's edge
        T.dot(x, r - 2, 'ar_skin', 7.4 - 1.0 * (x == 23))
    return r


def bite(T, P, p):
    """The elder's hand going up with a hushpuppy and down again."""
    r = P['deck'] - 8
    k = REACH.get(p, 0)
    if k == 0:
        return
    y = r - 1 - (0 if k == 1 else 3)
    if k == 1:
        T.dot(33, y + 2, 'ar_cloth_plum', 4.8)
    else:                                                    # the elbow stays down while the hand is at the mouth
        for x, row, st in ((33, r - 1, 4.8), (33, r, 3.6), (32, r - 1, 3.6)):
            T.dot(x, row, 'ar_cloth_plum', st)
    T.dot(32, y + 1, 'ar_skin', 5.0)
    T.dot(32, y + 2, 'ar_skin', 4.2)
    for i, j, s in ((0, 0, 4.6), (1, 0, 6.6), (0, 1, 2.4), (1, 1, 4.6)):
        T.dot(32 - i, y - 1 + j, 'ar_lamp', s)


# ---- the heron

FEATHER = dict(k=('ar_heron', 0.2), b=('ar_heron', 2.0), B=('ar_heron', 3.6), l=('ar_heron', 5.4), g=('ar_heron', 6.8), G=('ar_heron', 4.6), w=('ar_heron', 9.4), e=('ar_hair', 0.0),
               y=('ar_cloth_yellow', 5.4), Y=('ar_cloth_yellow', 3.4), t=('ar_bark', 1.4))
UPRIGHT = ['......gg.........',
           '.....gg..........',
           '.....gG..........',
           '.....ggG.........',
           '......ggG........',
           '.......ggG.......']
BODY = ['.....lBBggG......',
        '...lBBBBBgG......',
        '..lBBBBBBgg......',
        '..BBBBbBBBg......',
        '.BBBbbBBBbg......',
        '.bBbbBBBbb.......',
        'kbbbbbbbb........',
        'kkbbbb...........']
STAND = ['k....t..t........',
         '.....t..t........',
         '.....t..t........',
         '.....t..t........',
         '.....t..t........',
         '.....tt.tt.......']
HERON = {
    'rest': ['......kkk........',
             '....kkwwww.......',
             '...k..wweyyyyy...',
             '......gwwYYY.....'] + UPRIGHT + BODY + STAND,
    'half': ['.................',
             '........kkk......',
             '......kkwwww.....',
             '.....k..wweyyyyy.',
             '........gwwYYY...',
             '.......gg........',
             '......gg.........',
             '......ggG........',
             '.......ggG.......',
             '.......gggG......'] + BODY + STAND,
    'lean': ['..................',
             '..................',
             '..................',
             '..................',
             '.........kkk......',
             '.......kkwwww.....',
             '......k..wweyyyyy.',
             '.........gwwYYY...',
             '........gg........',
             '.......ggG........',
             '.......ggG........',
             '...lBB.gggG.......',
             '..lBBBBBggG.......',
             '.lBBBBBBBgG.......',
             '.BBBBbBBBgg.......',
             'bBBBbbBBBbg.......',
             'bbBbbBBBbb........',
             'k.bbbbbb..........',
             '......t.t.........',
             '......t..t........',
             '......t..t........',
             '......t...t.......',
             '......t...t.......',
             '......tt..tt......'],
    'tuck': ['.................',
             '.................',
             '.................',
             '.....kkk.........',
             '...kkwwww........',
             '..k..wweyyyyy....',
             '.....gwwYYY......',
             '.....gggG........',
             '......gggG.......',
             '.......gggG......'] + BODY + STAND,
    'front': ['......kk.........',
              '.....wwwk........',
              '.....ewyw........',
              '.....wyYg........'] + UPRIGHT + BODY + STAND,
    'away': ['.....kkk.........',
             '....wwwwkk.......',
             'yyyyewww..k......',
             '..YYYwwg.........'] + UPRIGHT + BODY + STAND}


def heron_at(p):
    """The joke of the picture: it watches, leans a step nearer, is seen, pulls in its neck and studies the lake."""
    for upto, name in ((7, 'rest'), (9, 'half'), (14, 'lean'), (16, 'tuck'), (17, 'front'), (25, 'away'), (26, 'front'), (31, 'rest')):
        if p <= upto:
            return name


def stump(T, P):
    """A cypress stump, broken off long ago, its foot spreading in the water."""
    x0, x1, top = P['stump']
    edge = top + np.interp(XX, [0, 3, 7, 11, 12, 14, 16, 18], [0, 0, 0, 0, 1, 1, 3, 5])
    on = (XX >= x0) & (XX <= x1 + (YY - top) * 1.0) & (YY >= np.round(edge))
    T.put(on, 'ar_bark', whole(2.4 + 0.5 * np.sin(XX * 1.1 + 0.3 * YY) + 2.0 * vn(XX, YY * 0.35, 1.7, 6), 2))
    T.put(on & ~shifted(on, 0, 1), 'ar_bark', 6.0)


# ---- the fryer

# a deep wire basket: a bright rim, the catch showing through the mesh
WIRE = {'full': ['...dddd.t',
                 't.dPPFFtt',
                 'ttPdddd.t',
                 'XXXXXXXXX',
                 'iPFFdPFFi',
                 'XXXXXXXXX',
                 '.idddddi.'],
        'bare': ['.........',
                 '.........',
                 '.........',
                 'XXXXXXXXX',
                 'xixixixix',
                 'ixixixixi',
                 '.xxxxxxx.'],
        'tip': ['......XX.',
                '....XXPFX',
                '..XXPFFXi',
                '..dFFXXi.',
                'tdPFdXi..',
                'ttFFd....',
                'tddd.....']}


def elbow(a, b, bone, side):
    """The elbow between shoulder a and hand b, both bones `bone` long, hanging below the line between them; side 1 for someone facing left, -1 for right."""
    d = np.hypot(b[0] - a[0], b[1] - a[1])
    turn = np.arctan2(b[1] - a[1], b[0] - a[0]) - side * np.arccos(min(1.0, d / (2 * bone)))
    x, y = a[0] + bone * np.cos(turn), a[1] + bone * np.sin(turn)
    near = [(int(np.floor(x)) + i, int(np.floor(y)) + j) for j in (0, 1) for i in (0, 1)]        # of the pixels round it the one that keeps the arm's length best
    return min(near, key=lambda c: (round(abs(np.hypot(c[0] - a[0], c[1] - a[1]) + np.hypot(c[0] - b[0], c[1] - b[1]) - 2 * bone), 3), np.hypot(c[0] - x, c[1] - y)))


def cooks_arm(T, a, b, side=1):
    """The cook's near arm, 6 px in every pose: a short sleeve, a bare forearm, and a hand a pixel wider than the wrist."""
    c = elbow(a, b, 3.0, side)
    bent(T, [a, c, b], 'ar_skin', (4.0, 2.4))
    for x, y in pk.line(*a, *c)[:2]:
        T.dot(x, y, 'ar_cloth_teal', 4.6)
        T.dot(x, y + 1, 'ar_cloth_teal', 3.4)
    for j, st in ((-1, 5.0), (0, 5.0), (1, 3.6)):
        T.dot(b[0], b[1] + j, 'ar_skin', st)


def bent(T, pts, name, steps):
    """An arm: two pixels thick along (x, row) points; steps: (lit, shaded)."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for x, y in pk.line(x0, y0, x1, y1):
            T.dot(x, y + 1, name, steps[1])
        for x, y in pk.line(x0, y0, x1, y1):
            T.dot(x, y, name, steps[0])


def kitchen(T, P, p):
    """The cook at the hatch, the fryer, the wire basket's round, and the lined basket that is filled, handed on inside and replaced."""
    top, sill = P['hatch']
    hx0, hx1 = P['hatch_x']
    K = Tones()
    # a shelf at the back with a few jars
    box(K, 41, top + 4, 45, top + 4, 'ar_wood', 5.0)
    for x, h, ramp, st in ((41, 2, 'ar_cloth_green', 4.4), (43, 3, 'ar_wood', 7.0)):
        box(K, x, top + 4 - h, x + 1, top + 3, ramp, st)
    away = 18 <= p <= 21
    leans = {4: -1, 5: -2, 6: -2, 7: -1, 11: -1, 12: -1, 13: -1, 16: -5, 17: -3, 23: -3, 24: -5}.get(p, 0)
    K.sprite(COOK, 55 + leans, sill - 1, COOK_INK, flip=away)
    sx = 57 + leans
    # the vat, its oil, and the basket in it
    vx, vt = 46, sill - 3
    inside = 9 <= p <= 27
    lift = {28: 2, 8: 0}.get(p, 0)
    kind = None if inside else 'tip' if p in (5, 6) else 'bare' if p in (7, 8) else 'full'
    bx = {4: 43, 5: 40, 6: 40, 7: 43}.get(p, 46)
    by = sill - 5 + lift
    hand = (sx - 2, sill - 2)                                # at rest on the counter
    if kind:
        K.sprite(WIRE[kind], bx, by, FOOD)
        # its handle, down to a hand held at the chest, clear of the face
        hand = (51, sill - 5) if kind == 'tip' else (min(bx + 10, sx - 3), by - 1)
        for x, y in pk.line(bx + 8, by - 3 if kind == 'tip' else by - 1, *hand):
            if x > bx + 7:
                K.dot(x, y, 'ar_iron', 3.0)
    box(K, vx, vt, vx + 8, sill - 1, 'ar_iron', 5.4)
    box(K, vx + 6, vt, vx + 8, sill - 1, 'ar_iron', 3.8)
    box(K, vx, vt, vx + 8, vt, 'ar_iron', 8.4)
    if inside:
        for x in range(vx + 1, vx + 8):
            K.dot(x, vt, 'ar_lamp', 5.0 + 1.6 * (np.sin(2 * np.pi * (p / 8.0 + x * 0.37)) > 0.2))
        if p in (11, 12, 13):                                # the next pieces, still pale with cornmeal
            hand = (52, vt - 4)
            K.dot(51, vt - 3 + p - 11, 'ar_maple', 8.6)
            K.dot(50, vt - 3 + p - 11, 'ar_maple', 7.6)
    # the lined basket on the counter
    full = 6 <= p <= 19
    cx, cy = {16: (40, 3), 17: (42, 3), 18: (55, -2), 19: (59, -2), 20: (99, 1), 21: (57, -1), 22: (55, -1), 23: (43, 3), 24: (40, 3)}.get(p, (39, 0))
    if 16 <= p <= 24:
        hand = (cx + 8, sill - 1 - cy)
    if not away:
        cooks_arm(K, (sx + 1, sill - 5), hand)
    K.sprite(SOME if p == 5 else FULL if full else EMPTY, cx, sill - 1 - cy, FOOD)
    if away:
        cooks_arm(K, (57, sill - 5), (60, sill - 3), side=-1)
    on = (K.step >= 0) & (XX >= hx0) & (XX <= hx1) & (YY > top) & (YY < sill)
    for i, name in enumerate(K.names):
        m = on & (K.name == i)
        T.put(m, name, K.step)


def steam(out, P, p):
    """One slow column off the fryer, out under the eave and away to the right."""
    pts = P['steam']
    c = np.interp(-YY, [-r for r, _, _ in pts], [x for _, x, _ in pts])
    w = np.interp(-YY, [-r for r, _, _ in pts], [h for _, _, h in pts])
    t = p / BEATS
    c = c + 0.12 * w * np.sin(2 * np.pi * (YY / 11.0 + 2 * t))
    n = 0.5 + 0.28 * np.sin(2 * np.pi * (YY / 9.5 + 2 * t) + XX * 0.55) + 0.24 * np.sin(2 * np.pi * (YY / 5.7 + 3 * t) - XX * 0.8 + 1.0)
    a = np.clip(1 - np.abs(XX - c) / w, 0, 1) ** 0.8 * np.clip(0.35 + 0.8 * n, 0, 1)
    # thick when the basket comes up, and when the next pieces go in
    lag = np.interp(YY, [0, pts[0][0]], [7.0, 0.0])
    q = np.mod(p - lag, BEATS)
    s = 0.34 + 0.4 * np.maximum(ease(1 - np.abs(np.mod(q - 1 + 16, 32) - 16) / 6.0), 0.8 * ease(1 - np.abs(q - 14) / 5.0))
    lo, hi = pts[-1][0], pts[0][0]
    a = np.where(YY > P['eave'], np.where(YY > P['eave'] + 5, 0.2, 0.5) * a, a)
    a = a * s * np.clip((YY - lo) / 9.0, 0, 1) * (YY <= hi)
    if P['calm']:
        a = a * np.where(YY < 30, np.clip((XX - 55) / 4.0, 0, 1), 1)
    a = (np.round(a * 12) / 12)[..., None]
    ink_ = colours('ar_steam', np.where(YY > P['eave'], 8.6, 6.0 + 0.6 * n))
    out[:] = out * (1 - a) + ink_ * a


def frame_at(p, art):
    P = PLAN[art]
    out = np.zeros((N, N, 3))
    backdrop(P).lay(out)
    lake(out, P, p)
    T = Tones()
    stilts(T, P)
    shack(T, P)
    kitchen(T, P, p)
    counter(T, P)
    T.lay(out)
    steam(out, P, p)
    T = Tones()
    deck(T, P)
    rail(T, P)
    bulbs(T, P)
    r = diners(T, P, p)
    supper(T, P)
    T.sprite(PUPS, 31, r + 4, FOOD)
    T.sprite(FISH, 18, r + 4, FOOD)
    bite(T, P, p)
    stump(T, P)
    T.sprite(HERON[heron_at(p)], 0, P['stump'][2] - 1, FEATHER)
    T.lay(out)
    return out


ART = dict(
    sky=[(0, 1.6), (12, 3.0), (22, 4.6), (30, 6.4), (36, 8.0), (42, 9.2)], calm=0, horizon=42,
    woods=[(0, 2.6), (6, 3.4), (12, 1.6), (20, 2.2), (30, 3.2), (40, 2.0)],
    far=[(46, 5, 0.9, 1.6, 4.0), (40, 9, 0.6, 1.2, 4.6)],
    far_limbs=[[(46, 9), (44, 6), (43, 6)], [(46, 11), (48, 8), (50, 7)], [(47, 6), (48, 4)], [(45, 7), (44, 4)], [(40, 12), (38, 10)], [(40, 11), (42, 9)]],
    near=[(12.0, 5, 47, 1.7, 4.2, 1.0), (57, -8, 40, 3.4, 3, -1.0)],
    near_limbs=[[(13, 13), (10, 11), (6, 10), (3, 10)], [(8, 11), (6, 7)], [(5, 10), (4, 12)], [(13, 10), (16, 8), (20, 8), (22, 7)], [(17, 8), (18, 5)], [(20, 8), (21, 10)], [(13, 19), (17, 17), (22, 16), (25, 16)],
                [(19, 17), (21, 14)], [(23, 16), (24, 18)], [(12, 25), (9, 23), (5, 23)], [(7, 23), (5, 20)], [(13, 8), (12, 5), (9, 3)], [(13, 7), (14, 4), (17, 2)], [(12, 5), (12, 2)],
                [(56, 10), (51, 6), (47, 0)], [(58, 7), (62, 3)], [(51, 6), (50, 2)]],
    ripples=[(26, 54, 2, 0.34, 0.5), (34, 58, 4, 0.3, 0.3), (24, 62, 6, 0.3, 0.7)],
    glow=[(47, 55, 3, 0.34, 0.6), (48, 58, 7, 0.38, 0.9), (50, 60, 5, 0.30, 0.35), (45, 62, 9, 0.26, 0.1)],
    deck=50, deck_x=15, wall=38, eave=26, hatch=(28, 42), hatch_x=(40, 61), roof=[(40, 14), (65, 14), (65, 26), (35, 26)],
    back_stilts=[(24, 56), (39, 56), (52, 56)], stilts=[(18, 60), (31, 60), (45, 60), (59, 60)], balusters=[24, 30], post=27,
    string=(17, 27, 36, 26, 3), bulbs=[20, 25, 30, 34], table=(18, 39), stump=(-1, 12, 59),
    steam=[(38, 51, 2.4), (30, 52, 3.6), (24, 53.5, 4.6), (12, 57, 6.0), (0, 60, 7.0)])
FACE = dict(
    ART, sky=[(0, 1.4), (12, 2.6), (25, 4.2), (30, 5.6), (36, 7.6), (45, 9.2)], calm=28, horizon=45,
    far=[], far_limbs=[], near=[(12.0, 28, 50, 1.2, 3.2, 0.0), (60.5, -8, 40, 2.4, 3, 0.6)],
    near_limbs=[[(12, 33), (10, 31), (8, 31), (7, 29)], [(12, 38), (14, 36)], [(60, 13), (57, 9), (56, 5)], [(61, 8), (63, 5)], [(60, 20), (57, 17)]],
    ripples=[(26, 57, 2, 0.34, 0.5), (34, 61, 4, 0.3, 0.3)], glow=[(47, 58, 3, 0.34, 0.6), (48, 61, 7, 0.38, 0.9), (47, 63, 9, 0.28, 0.1)],
    deck=53, eave=30, hatch=(31, 45), roof=[(38, 26), (65, 26), (65, 30), (35, 30)],
    back_stilts=[(24, 59), (39, 59), (52, 59)], stilts=[(18, 62), (31, 62), (45, 62), (59, 62)], post=30, string=(17, 30, 36, 30, 2), stump=(-1, 12, 61),
    steam=[(41, 51, 2.4), (35, 54, 3.4), (30, 58.5, 4.0), (20, 61, 5.0), (6, 63, 5.0)])
PLAN = {True: ART, False: FACE}


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1280 0E80 1680 1280 5880 7080 16AF 1C8B 2C50 1880 1280 1980 1A80 7F80 8A80 2480 2880 3B80 2580 2780 4F80 2680 2080 2D80 2880 2A80 5280 2880 9980 9A80 2A4F 22FC 2933 2A5E 2F5E 3B8B 2A80 2C80 5680 2C80 1E80 2280 2C93 2584 326C 2E80 2F80 5A80 308E 3C82 507D 3280 3280 5E80 329E 35F6 46AD 32D7 2B2E 3702 3480 2980 4C80 3580 3680 6180 37AA 38B2 5E3A 3854 3C54 4A42 3880 2C80 3280 3980 3980 6580 3A7F 3267 3B6E 3A80 9F80 9E80 3B80 7980 4880 3C19 3C69 6280 3C80 2E80 5080 3D80 3C80 6980 3FBA 3EF1 664B 3FD4 37C8 4280 402F 4418 5095 4263 4196 6A31 4271 3482 3680 4380 3880 3C80 4434 4D87 5BBC 4480 3280 5580 4645 3E9E 4690 46AB 45F7 6D9E 4880 2A80 6680 491C 478F 7260 4A80 5880 6B12 4B80 2580 2C80 4C33 42AE 698B 4C3C 3E73 3DEC 4C66 3FBF 6433 4C80 3080 2680 4C80 3680 5A80 4D3E 455D 4D80 4EF3 4BF1 764A 4F06 4E45 7069 4F81 4499 477C 507B 5484 5C8F 52E6 446B 6AA0 5354 4B49 5167 5480 454A 40AF 5480 6380 6B80 5490 3A90 5E69 54D4 51E4 774E 573A 4B3A 4A80 5780 6E80 8E80 579C 4310 65B1 5880 2C80 2D80 5980 47AC 6E39 5A88 525E 5932 5B2A 5222 7C4E 5B9A 59B8 79BC 5D4C 5146 502D 5D80 6D80 7E80 5E22 4580 619B 5E80 6E80 7280 5EB3 384C 39E6 5FE4 5F1B 680B 6005 49B9 3FD7 616F 5801 5CD6 61CD 4AD5 6EF5 61EA 4496 59E5 6229 5E1A 7F3C 6272 56A8 5580 6280 5280 7D80 6780 4780 5D81 67D3 4DDE 7138 685B 65BC 8119 6880 5580 7F80 6880 7980 7980 6A80 3F80 8280 6A80 5380 4480 6AF5 5950 5D1E 6CA1 62AB 62FC 6DAC 6701 85F5 6E84 5095 7464 6F80 5880 8280 6FD7 55A3 6BDC 7080 4D80 3D80 7082 6A43 6D35 7280 4F80 6D80 72A9 5D80 4E80 7380 8380 9080 7480 3E80 3280 757B 538E 7667 75C0 5C31 4880 7709 6F94 8BA3 77AC 5D5A 5EA5 789A 6FE3 7142 796B 5A50 6F2B 79C2 6E91 6A81 7A32 5D59 85BB 7A80 9080 A880 7C3A 67C7 5863 7C80 6E80 8E80 7C91 56A7 7840 7DB3 53B3 3E80 7F75 7F67 7A95 8094 6542 4D0F 8144 774D 9183 81DD 56A3 6A0C 837A 4A74 2C83 8380 4880 3580 8452 5F6E 71C0 8466 79DF 758A 8488 5E80 4980 84AA 71A2 6380 857E 5A8B 7685 8680 6280 8480 86A7 7DBD 7CA7 8852 59E1 6494 89F4 7E91 9680 8B97 87C0 8169 8C00 5880 4080 8C70 6E0B 50CA 8D80 5680 3980 8DCF 7BE1 6E53 8E33 5F49 7569 8E80 2280 3280 8E80 6180 A180 8F8D 7E80 9980 9080 6680 8280 91DD 6458 49B6 925B 86C5 9B16 92FE 6C17 5F3A 9380 5280 2E80 948F 8BB5 884A 963E 78FF 5A00 9680 818E 9C80 982D 6268 74CA 9880 A580 AB80 99A1 860C 77B9 9A50 8F10 9F7B 9B80 6980 8180 9B86 868C 9F80 9C97 980C 8A94 9D80 2680 3280 9E00 6FEA 5495 9E50 8234 64CB 9F20 6F5D 65EE 9F4A 8CE4 A1D3 A080 5C80 3C80 A16F 6590 7294 A1DB 90B6 8212 A280 B480 C080 A3AD 6DFC 7934 A3ED 9516 A498 A480 3680 3E80 A5C0 84FF 5F90 A680 8C80 6E80 A780 6780 4880 A780 9A5A 9043 AA80 6980 7080 AB69 9D8B A8AC AC80 4680 4B80 AE80 6A80 4680 AE80 7380 5380 AF80 7180 7D80 B380 5680 5780 B3F1 A580 989C B480 6C80 6F80 B5C1 A9DF AE78 B880 3380 3580 B980 6E80 3080 BA80 7480 7C80 BB80 6680 6480 BB80 7780 4F80 BD80 7080 6E80 BD88 78FB 3C04 BE80 9C80 6E80 C2DA 8280 4911 C380 3C80 3880 C480 7880 7A80 C480 8C80 3080 C627 9E97 A55A C680 7480 6C80 C73C 8C14 543C C880 8480 5880 C95A A7E3 AB22 CA80 AA80 7B80 CAED 94C9 5F12 CC80 7B80 6E80 CC80 7C80 3080 CD88 B2B2 B147 CE80 4580 3B80 CE80 7C80 7880 CE80 D080 CE80 D280 5280 4780 D480 8480 7A80 D580 6080 5280 D689 D683 D07C D880 6D80 5E80 D880 8A80 3680 D980 8B80 7C80 DC83 DC80 D082 DE80 9280 7E80 DE80 9E80 7080 DE80 A080 5080 E092 A6B8 5ADE E180 5E80 4A80 E236 7DED 69ED E380 6A80 5480 E380 9980 3C80 E480 7580 5F80 EE80 A880 4280 EE80 B680 8C80 EF80 BC80 4580 F06B E870 D674 F080 C2B7 7802 F480 EC80 DC78 F880 F17F E17E F8C5 D8AE 9922 FA80 B680 4880 FB7F CC7E 7380 FB80 C080 5A80 FB80 C380 6380 FC79 D798 8A60 FC7F CA7F 6B80 FD5A D54E 8373 FE63 D450 7C6D FF70 DE8F 8ECB FF80 E480 A280'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(frame_at(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'supper')


if __name__ == '__main__':
    skies = {'dusk sky': [(0, pk.shade('ar_dusk', 1.4)), (63, pk.shade('ar_dusk', 4.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
