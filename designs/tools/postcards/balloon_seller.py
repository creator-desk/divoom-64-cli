"""balloon-seller: a balloon seller looks for a runaway balloon under the wrong side of the bunch while a child fetches it; a park in Mexico City, Mexico, for 18 March 2028, on a 64x64 LED panel.

The picture. A path strewn with fallen flowers runs through a park in the soft light of an afternoon. A near jacaranda stands at the right edge and holds its violet boughs over everything, low gold sun in the gaps; more jacarandas in flower stand in the haze behind a clipped hedge. A seller in a cream shirt and jeans walks half hidden under a great bunch of round and long balloons, one of them over the hair, all their strings in one fist. A child in a yellow shirt stands at the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One orange balloon has slipped out of the fist and rises to the bough at the right; the child points at it with a straight arm. The seller looks up and sees nothing but the bunch, turns round and goes to look on the other side, bunch and all, where it is not. Meanwhile the child takes the string that hangs from the bough and pulls the balloon down hand over hand.

How the loop closes. The seller walks back the same way, the child steps up and holds out the string, the seller takes it, and the balloon goes back to its place at the right edge of the bunch. There it hangs for a while until its string slips out of the fist again. Balloon and string are in view in every frame. The petals leave the blossom, drift down and lie in the carpet, each once a loop.

The face. Clock and date stand on the plain soft blue with the dark text pair. The bunch is broad and low, all of it below row 28, and the runaway rises at the right edge beyond column 54. Nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, each from a page that was read. Bosque de Chapultepec on how jacarandas came to the city: they flower in spring and can reach about 30 m. Wikipedia on Jacaranda mimosifolia: up to 20 m, thin grey-brown bark, violet flowers up to 5 cm long in panicles of 30 cm. El Universal on the balloon sellers of the Alameda: about a hundred simple balloons sold a day, clusters of balloons waiting to be sold; the figures of animals and cartoons it also tells of are left out here. Not found in any page read: how a bunch is held, how wide it is, how large a balloon is.

Sizes. The seller stands 29 rows high in the art, taken as 1.7 m, so 17 px to the metre; the child 21 rows, 1.2 m. A round balloon is 9 by 10 px, a little over 0.5 m; the bunch 44 px, 2.6 m. On the face the seller is 24 rows, the child 20, a balloon 8 by 9, the bunch 47.

Where it departs from them. Balloons are nearly twice life size and there are seventeen in the art and twelve on the face, not a hundred, so that each reads as one. Heads are larger than life. The trees are far smaller than 20 m, or none would show its blossom. A string is one pixel, about 6 cm.

New here: `balloon` (round or long, tilted), `knot`, `bunch`, `thread`, `blossom`, `limb`, `far_wood`, `petals`, `arm` (two bones of fixed length, the hand wider than the wrist), `leg`, `seller`, `child`. No new ramps.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'balloon-seller'
FRAMES, SPEED = 48, 200
META = {"title": "The Balloon Seller", "category": "creative",
        "description": "Half hidden under a huge bright bunch, a balloon seller crosses a Mexico City park beneath violet jacarandas. One balloon slips away and a child points at it, but the seller sees nothing except balloons and goes to look on the wrong side. The child takes it by the string and brings it back. "
                       "#mexicocity #jacaranda #balloons #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_lateafternoon': pk.make_ramp(['#3C5A9C', '#6C8ABC', '#A8B2C2', '#E2C6A4', '#F8DEA4', '#FFF2CC']),
    'mx_willow': pk.make_ramp(['#0C2832', '#184840', '#38743C', '#78A03C', '#BCCA5C', '#F4F0A4']),
    'mx_marigold': pk.make_ramp(['#5A1E34', '#A8441E', '#E8820E', '#FFB220', '#FFD860', '#FFF4B8']),
    'mx_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'mx_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mx_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'mx_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mx_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('mx_lateafternoon',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# ground: first row of the lawn, first row of the path; foot: row the soles stand on; torso, legs: rows of the seller's body and legs; fist: the hand that holds the strings, seen from the middle of the seller's shoulders; bone, small: the bones of the seller's and the child's arms
PLAN = {
    True: dict(lawn=43, path=53, foot=60, torso=10, legs=10, fist=(8.4, -6), bone=5.5, cbody=6, clegs=6, small=3.8,
               sky=[(0, 2.2), (12, 3.0), (24, 4.4), (40, 6.0)]),
    False: dict(lawn=47, path=55, foot=62, torso=8, legs=7, fist=(8.4, -4), bone=4.8, cbody=6, clegs=5, small=3.6,
                sky=[(0, 2.4), (12, 2.7), (25, 3.5), (33, 4.8), (44, 6.0)]),
}
SELLER_X, CHILD_X = 24, 50                                                    # middle of the shoulders when they stand beside each other


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, on=None):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    m = B.step >= 0 if on is None else (B.step >= 0) & on
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= r


def stroke(T, a, b, name, step, r=.6):
    """A straight limb or branch from a to b."""
    T.put(along(a, b, r), name, step)


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; side 1 bends it below the line of a reach to the right."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the park
def blossom(T, blobs, seed, sun=0.0, gaps=False):
    """Violet clouds of blossom: overlapping billows (x, y, radius), later ones in front, each lit from the upper left, with ragged edges and small gaps for the sky."""
    rag = 2.6 * (vn(XX / 1.5, YY / 1.5, 1.0, seed) - .5)
    tuft = vn(XX / 1.9, YY / 1.5, 1.0, seed + 1) - .5
    crown = np.zeros((N, N), bool)
    for x, y, r in blobs:
        on = np.hypot((XX - x) / 1.25, YY - y) + rag < r
        crown |= on
        up = -(.45 * (XX - x) / 1.25 + .9 * (YY - y)) / r
        T.put(on, 'mx_jacaranda', whole(np.clip(4.9 + sun + 1.5 * up + 2.2 * tuft, 2.4, 8.4), 2))
    if gaps:
        hole = (vn(XX / 2.4, YY / 1.7, 1.0, seed + 7) > .845) & crown
        hole &= shifted(hole, 1, 0) | shifted(hole, -1, 0)
        T.put(hole, 'mx_lateafternoon', 6.8)                                     # low sun through the gaps


def limb(T, pts, ra, rb, step):
    """A branch through points, thinner toward its end, lit along its left side."""
    n = len(pts) - 1
    for i in range(n):
        r = ra + (rb - ra) * (i + .5) / n
        on = along(pts[i], pts[i + 1], r)
        T.put(on, 'mx_bark', step)
        if r > .9:
            T.put(on & ~shifted(on, 1, 0), 'mx_bark', step + 1.6)


def far_wood(T, art):
    """The other side of the park in the haze: jacarandas in flower on thin trunks, a clipped hedge at their feet."""
    L = PLAN[art]['lawn']
    for x, y, r, s in FAR[art]:
        limb(T, [(x + 1, L), (x, L - 5), (x - 1, L + y)], .6, .5, 4.4)
        limb(T, [(x, L - 4), (x + 3, L + y)], .5, .5, 4.4)
        d = np.hypot((XX - x) / 1.45, YY - L - y) + 1.8 * (vn(XX / 1.8, YY / 1.5, 1.0, 60 + x) - .5)
        T.put((d < r) & (YY < L), 'mx_jacaranda', whole(s - .4 - .16 * (YY - L - y) - .05 * (XX - x) + 1.3 * (vn(XX / 1.9, YY / 1.5, 1.0, 70 + x) - .5), 2))
    hedge = L - 3 - np.round(1.2 * vn(XX / 4.0, 0 * XX, 1.0, 71))
    T.put((YY >= hedge) & (YY < L), 'mx_willow', whole(3.2 + 1.2 * (vn(XX / 2.0, YY / 1.4, 1.0, 72) - .5) + 1.2 * (YY == hedge), 2))


# the far trees: column, row of the crown's middle from the lawn, radius, step
FAR = {True: [(2, -11, 5.4, 5.9), (40, -12, 6, 5.9), (60, -10, 5.4, 5.7), (20, -10, 5, 6.1)], False: [(3, -11, 5, 5.7), (20, -10, 5, 5.9), (41, -12, 7, 5.7), (61, -10, 5.4, 5.5)]}


def ground(T, art):
    """Lawn and path, sun and shade lying across both, and the carpet of fallen blossom."""
    P = PLAN[art]
    L, W = P['lawn'], P['path']
    shade = vn(XX / 9.0 + YY * .10, YY / 2.6, 1.0, 81)
    T.put(YY >= L, 'mx_willow', whole(3.4 + 1.6 * (shade > .58) + .8 * (vn(XX / 2.4, YY, 1.0, 82) - .5), 2))
    T.put(YY >= W, 'mx_haywood', whole(4.3 + 1.5 * (shade > .56) - .05 * (YY - W), 2))
    T.put(YY == W, 'mx_haywood', 3.4)
    fall = (YY > L) & (vn(XX / 2.3, YY * 1.7, 1.0, 83) > .66 - .10 * np.abs(XX - 34) / 34) & (np.mod(YY - L, 2) == 1)      # level dashes on every second row, so that no two join into a sign
    fall &= ~box(40, P['foot'] - 20, 60, P['foot'] - 9)                         # nothing beside the child's face
    fall &= shifted(fall, 1, 0) | shifted(fall, -1, 0)
    T.put(fall & (YY < W), 'mx_jacaranda', whole(4.6 + 1.2 * (shade > .55), 2))
    T.put(fall & (YY > W), 'mx_jacaranda', whole(5.0 + 1.2 * (shade > .52), 2))


def tree(T, art):
    """The near jacaranda: its trunk stands at the right edge, its boughs reach over the path."""
    if art:
        blossom(T, [(2, 10, 6), (9, 4, 7), (20, 2, 6), (31, 0, 5), (3, 1, 6), (42, 1, 5), (52, 1, 6), (47, 8, 4), (60, 3, 6), (63, 12, 4.5), (55, 10, 3.4)], 90, gaps=True)
        limb(T, [(63, 52), (62.4, 40), (63, 28), (61, 17), (55, 10), (48, 6)], 2.1, .5, 2.2)
        limb(T, [(61, 17), (63.5, 8)], 1.1, .8, 2.2)
        limb(T, [(0, 17), (4, 12), (10, 8)], .9, .5, 2.4)
        blossom(T, [(58, 6, 4.4), (43, 3, 4.6), (8, 5, 3.6), (63, 11, 3), (51, 11, 2.4)], 93)
    else:
        limb(T, [(63.4, 56), (62.8, 44), (63.4, 32), (62, 20), (60, 13)], 1.9, .8, 2.2)
        blossom(T, [(64, 2, 6), (60, 5, 3.6), (64, 11, 5)], 90)
        blossom(T, [(0, 3, 6), (0, 13, 5.5), (-1, 22, 4)], 91)


# ---- balloons
# colour of each: ramp, step. Neighbours stand near each other in lightness and far apart in hue
HUES = dict(y=('mx_paint_yellow', 5.6), p=('mx_wallpink', 5.4), b=('mx_wallblue', 6.1), t=('mx_cloth_teal', 5.6), o=('mx_marigold', 4.9), l=('mx_willow', 7.2))


def balloon(T, x, y, hue, a=4.4, b=4.9, tilt=0.0):
    """A balloon with its middle at (x, y), half as wide as a and half as tall as b: a little narrower below, a shaded edge, one soft highlight at the upper right, a knot. A long one has b far over a."""
    name, s = HUES[hue]
    c, q = np.cos(tilt), np.sin(tilt)
    u, v = (XX - x) * c + (YY - y) * q, (YY - y) * c - (XX - x) * q
    d = np.hypot(u / (a * (1 - .13 * v / b)), v / b)
    on = d <= 1
    tone = s + .7 * (u / a * .6 - v / b * .8) - 1.0 * ((d > .80) & (u - v * a / b < 0)) - .5 * (d > .8)
    T.put(on, name, whole(tone, 2))
    hx, hy = x + (.42 * a) * c + .5 * b * q, y - .5 * b * c + .42 * a * q
    T.put(on & (np.abs(XX - hx) <= .95) & (np.abs(YY - hy) <= .5), name, s + 1.6)
    kx, ky = knot(x, y, b, tilt)
    T.dot(kx, ky, name, s - 1.6)


def knot(x, y, b=4.9, tilt=0.0):
    return x - (b + .4) * np.sin(tilt), y + (b + .4) * np.cos(tilt)


# the bunch, seen from the fist, from back to front: x, y, hue, half width, half height, tilt; the last one is the one that slips away
BUNCH = {
    True: [(-2, -29, 't', 2.7, 6.4, .14), (-23, -22, 'o', 2.6, 6.8, -.5), (12, -25, 'l', 2.6, 6.4, .55),
           (-9, -27, 'p'), (5, -26, 'y'), (-12, -12, 't'), (-16, -22, 'b'), (12, -20, 'b'), (-3, -21, 'o'), (-20, -14, 'y'), (4, -17, 't'), (-10, -17, 'l'), (-18, -6, 'p'), (-4, -13, 'b'), (5, -11, 'p')],
    False: [(-28, -10, 'o', 2.4, 6.4, -.45), (7, -11, 'p', 2.4, 5.6, .5), (-24, -9, 'y'), (-16, -12, 'b'), (-9, -11, 'p'), (-2, -12, 'y'), (4, -10, 't'), (-25, -3, 'p'), (-18, -1, 'o'), (-12, -6, 'l')],
}
OVER = {True: [(-13, -6, 'y')], False: [(-5, -9, 'b')]}                      # in front of the seller's hair, never of the face
SLOT = {True: (12, -12, 'o'), False: (11, -9, 'o')}
STRINGS = {True: [(1, -11, 4.8), (-5, -8, 7.0), (5, -6, 7.0)], False: [(0, -7, 4.6), (4, -6, 7.6)]}          # the strings one sees between the balloons and the fist


def size(art):
    return (4.4, 4.9) if art else (4.0, 4.5)


def bunch(T, art, x, y):
    """The whole bunch over the fist at (x, y), strings first, so that they end under the balloons."""
    for dx, dy, light in STRINGS[art]:
        thread(T, (x + dx, y + dy), (x, y - 2), 0, light)
    for q in BUNCH[art]:
        balloon(T, x + q[0], y + q[1], q[2], *(q[3:] or size(art)))


def thread(T, a, b, sag=0.0, light=7.6):
    """A string one pixel wide from a to b."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1)) + 1
    for t in np.linspace(0, 1, n + 1):
        T.dot(a[0] + (b[0] - a[0]) * t + sag * np.sin(np.pi * t), a[1] + (b[1] - a[1]) * t, 'mx_paint_cream', light)


# ---- the people. Letters: h hair, H lit hair, s skin, n nose in profile, m mouth, e eye
def ink(skin, hair):
    return dict(h=('mx_hair', hair), H=('mx_hair', hair + 1.2), s=('mx_skin', skin), n=('mx_skin', skin + .7), m=('mx_skin', skin - .9), e=('mx_hair', 0))


SELLER, CHILD = ink(4.4, .8), ink(3.6, .3)
SHIRT, JEANS = ('mx_paint_cream', 7.0), ('mx_wallblue', 3.0)
TEE, SHORTS = ('mx_paint_yellow', 6.2), ('mx_cloth_teal', 4.0)
# profiles that look right, 7 columns and 8 rows: upright front, one nose pixel, skin before the mouth, a full chin on the collar
LEVEL = ['.hhhh..',
         'hhHHhh.',
         'hhhhss.',
         'hhhsss.',
         'hhsses.',
         '.hssssn',
         '.ssmms.',
         '..ssss.']
RAISED = ['..hhh..',
          'hhHhss.',
          'hhhsss.',
          'hhsses.',
          'hhssssn',
          '.ssmms.',
          '.sssss.',
          '..ssss.']
BOB = ['.hhhh..',
       'hhHHhh.',
       'hhhhhs.',
       'hhhsss.',
       'hhsses.',
       'hhssssn',
       'hhsmms.',
       '.hssss.']
BOB_UP = ['.hhhh..',
          'hhHhhs.',
          'hhhsss.',
          'hhsses.',
          'hhssssn',
          'hhsmms.',
          'hhssss.',
          '.hssss.']
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to fingertips, for the report


def arm(T, who, a, c, bone, side, cloth, skin, r, dim=0.0, hand='fist', edge=0):
    """An arm of one length: sleeve to the elbow, bare forearm, a hand wider than the wrist. The hand comes to c, or as near as the arm reaches. Returns where the hand is."""
    a, c = np.array(a, float), np.array(c, float)
    d = np.hypot(*(c - a))
    if d > 2 * bone:
        c = a + (c - a) * 2 * bone / d
    e = elbow(a, c, bone, side)
    if edge:                                                                   # lies on the shirt: a line of shade parts them
        T.lift(along(a, e, r + 1.1) & T.isa(cloth[0]), -edge)
    T.put(along(e, c, r), 'mx_skin', skin - dim)
    T.put(along(a, e, r + .15), cloth[0], cloth[1] - dim)
    x, y = int(round(c[0])), int(round(c[1]))
    T.put(box(x - 1, y - 1, x + 1, y + 1) if hand == 'fist' else box(x, y - 1, x + 1, y), 'mx_skin', skin + .6 - dim)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    return x, y


def leg(T, hip, sole, way, tall, cloth, dim, bare=None):
    """A leg from the hip to the shoe on row `sole[1]`, the knee a little forward; bare: shorts, and skin below them."""
    knee = ((hip[0] + sole[0]) / 2 + .5 * way, hip[1] + tall * .45)
    ank = (sole[0], sole[1] - 1)
    if bare is None:
        T.put(along(hip, knee, 1.25) | along(knee, ank, 1.05), cloth[0], cloth[1] - dim)
    else:
        T.put(along(hip, ank, .8), 'mx_skin', bare - dim)
        T.put(along(hip, (hip[0], hip[1] + 1.4), 1.2), cloth[0], cloth[1] - dim)
    x = int(round(sole[0]))
    T.put(box(x - 1, sole[1], x + 1, sole[1]), 'mx_paint_cream', 7.4 - 2.2 * dim)
    T.dot(x - way, sole[1], 'mx_paint_cream', 5.6 - 2.2 * dim)


# ---- the tale, by pose
WALK = {0: 0, 5: -1, 6: -3, 7: -5, 8: -7, 17: -6, 18: -4, 19: -2, 20: 0}
STRIDE = {0: 0, 5: 1, 6: 2, 7: 3, 8: 4, 9: 0, 17: 1, 18: 2, 19: 3, 20: 4, 21: 0}
LOOKS = {0: 1, 3: -1, 16: 1}                                                  # the way the seller's face turns
TURNED = {0: 1, 4: -1, 16: 1}                                                 # and the body
CHIN = {0: 0, 2: 1, 3: 0, 10: 1, 13: 0}
FREE = {0: 'hang', 22: 'open', 24: 'lift', 25: 'hang'}                                    # the seller's free hand
CHILD_AT = {0: 0, 21: -2, 22: -4, 26: -2, 27: 0}
CHILD_DOES = {0: 'point', 10: 'rest', 11: 'reach', 12: 'pull', 13: 'haul', 14: 'pull', 15: 'haul', 16: 'hold', 22: 'give', 24: 'rest', 31: 'point'}
CHILD_WAY = {0: 1, 22: -1, 26: 1}
# the balloon that slips away: its middle, or None while it hangs in the bunch
LOOSE = {True: {0: (57, 26), 1: (59, 21), 2: (59, 17), 3: (59, 16), 12: (59, 19), 13: (59, 22), 14: (59, 26), 15: (59, 30), 21: (54, 29), 22: (47, 27), 23: (45, 26), 24: None, 29: (46, 25), 30: (49, 26), 31: (53, 27)},
         False: {0: (59, 29), 1: (59, 24), 2: (59, 19), 3: (59, 16), 12: (59, 19), 13: (59, 23), 14: (59, 28), 15: (59, 33), 21: (54, 34), 22: (45, 34), 23: (43, 35), 24: None, 29: (46, 34), 30: (50, 34), 31: (55, 33)}}


def seller(T, art, p, behind):
    """The seller. behind: what the bunch covers is painted first (body and arms), the balloons later."""
    P = PLAN[art]
    x, foot = SELLER_X + at_pose(WALK, p), P['foot']
    way, look = at_pose(TURNED, p), at_pose(LOOKS, p)
    hip, neck = foot - P['legs'], foot - P['legs'] - P['torso']
    k = at_pose(STRIDE, p)
    near, far = {0: (-2, 2), 1: (2, -2), 2: (0, 0), 3: (-2, 2), 4: (0, 0)}[k]
    up = {2: (0, 1), 4: (1, 0)}.get(k, (0, 0))                                   # the foot that swings past lifts a row
    # the free arm on the far side of the body when the seller goes left
    swing = {0: 0, 1: -3, 2: 0, 3: 3, 4: 0}[k]
    fx, fy = P['fist']
    fist = (x + fx, neck + 2 + fy)
    free = at_pose(FREE, p)
    hand = (x - 2.4 + swing, neck + 2 + 2 * P['bone'] - .5) if free == 'hang' else (x + 14, neck + 6) if free == 'open' else (x + 8.4, neck + 1)
    if way < 0:
        arm(T, 'seller', (x - 3.2, neck + 2), (x - 5.6 + swing, hand[1]), P['bone'], 1, SHIRT, 4.4, .95, .8)
    leg(T, (x + 1 * way, hip), (x + far * way, foot - up[1]), way, P['legs'], JEANS, .9)
    leg(T, (x - .5 * way, hip), (x + near * way, foot - up[0]), way, P['legs'], JEANS, 0)
    body = box(x - 3, neck + 1, x + 3, hip) | box(x - 2, neck, x + 2, neck)
    T.put(body, SHIRT[0], SHIRT[1])
    T.put(body & (XX <= x - 2), SHIRT[0], SHIRT[1] - 1.2)
    T.put(body & (XX >= x + 3), SHIRT[0], SHIRT[1] + .8)
    T.put(box(x - 3, hip, x + 3, hip), JEANS[0], JEANS[1] - 1)
    # the arm that holds the strings: always the same one, in front of the face on the way right, behind the head on the way left
    if way > 0:
        fist = arm(T, 'seller', (x + 2.5, neck + 2), fist, P['bone'], 1, SHIRT, 4.4, .95, .3)
        arm(T, 'seller', (x - 1.5, neck + 2), hand, P['bone'], 1, SHIRT, 4.4, .95, 0, 'fist', 1.8)
    else:
        fist = arm(T, 'seller', (x + 2.5, neck + 2), fist, P['bone'], 1, SHIRT, 4.4, .95)
    head = RAISED if at_pose(CHIN, p) else LEVEL
    T.sprite(head, x - 3, neck - 1, SELLER, look < 0)
    return fist


def child(T, art, p):
    """The child in a yellow shirt. Returns the hand that has the string."""
    P = PLAN[art]
    x, foot, way = CHILD_X + at_pose(CHILD_AT, p), P['foot'] + 1, at_pose(CHILD_WAY, p)
    does = at_pose(CHILD_DOES, p)
    hip, neck = foot - P['clegs'], foot - P['clegs'] - P['cbody']
    s = neck + 1.6
    near, far = (x - 1.6 * way, s), (x + 1.6 * way, s)
    long = 2 * P['small']
    down = (x - 2.8 * way, s + long - .4)
    A = dict(point=(down, (x + 1.6 * way + 5.8 * way, s - long * .74)), rest=(down, (x + 2.8 * way, s + long - .5)), reach=(down, (x + 8 * way, s - 5.6)),
             pull=((x + 5.5 * way, s + .5), (x + 7 * way, s - 5)), haul=((x + 6 * way, s - 4.4), (x + 6.5 * way, s + 1)), hold=(down, (x + 7 * way, s - 1.5)), give=(down, (x + 9.4 * way, s - 2)))[does]
    side = way
    d = 2 if x % 4 == 2 else 1.5
    far_hand = arm(T, 'child', far, A[1], P['small'], side, TEE, 4.0, .7, .2, 'open')
    if does == 'point':
        T.dot(far_hand[0] + (2 if way > 0 else -1), far_hand[1] - 2, 'mx_skin', 4.4)  # the finger
    leg(T, (x + 1 * way, hip), (x + d * way, foot), way, P['clegs'], SHORTS, .8, 3.6)
    leg(T, (x - 1 * way, hip), (x - d * way, foot), way, P['clegs'], SHORTS, 0, 3.6)
    body = box(x - 3, neck + 1, x + 2, hip) | box(x - 2, neck, x + 1, neck)
    T.put(body, TEE[0], TEE[1])
    T.put(body & (XX <= x - 2), TEE[0], TEE[1] - 1.2)
    T.put(box(x - 3, hip, x + 2, hip), SHORTS[0], SHORTS[1])
    near_hand = arm(T, 'child', near, A[0], P['small'], side, TEE, 3.8, .7, 0, 'open', .8)
    T.sprite(BOB_UP if does in ('point', 'reach', 'pull', 'haul') else BOB, x - 3 if way > 0 else x - 4, neck - 1, CHILD, way < 0)
    return near_hand if does == 'haul' else far_hand


def petals(T, art, p):
    """Fallen flowers on their way down: each leaves the blossom, drifts aside and lies down in the carpet, all within one loop."""
    L, W = PLAN[art]['lawn'], PLAN[art]['path']
    for i, (x, y, side, start, down) in enumerate(PETALS[art]):
        q = (p - start) % BEATS
        r = y + 1.7 * q
        if r < W + down:
            low = max(0, r - (28 if not art else y))
            u, v = int(round(x + side * low + .8 * np.sin(q * .9 + i) * (low > 0))), int(round(r))
            if art or v >= 28 or u < 10 or u > 54:
                T.dot(u, v, 'mx_jacaranda', 6.0 if v < L - 4 else 7.0)
                if q % 4 < 2 and (art or v >= 28):
                    T.dot(u + 1, v, 'mx_jacaranda', 5.0 if v < L - 4 else 6.0)


# column and row where each leaves the blossom, how far it drifts aside a row, its first pose, rows past the path's edge where it lies down
PETALS = {True: [(6, 14, .05, 0, 3), (11, 9, .10, 9, 7), (36, 6, .16, 4, 5), (44, 11, -.10, 17, 3), (57, 13, .08, 4, 7), (40, 5, .05, 23, 9), (35, 7, -.05, 28, 7), (14, 8, -.04, 24, 5), (47, 12, -.12, 1, 9), (3, 15, .12, 20, 9), (30, 5, .10, 14, 3)],
          False: [(6, 18, .22, 0, 3), (3, 24, .30, 9, 5), (8, 16, .10, 18, 7), (57, 14, -.30, 4, 3), (56, 15, -.55, 13, 5), (59, 12, -.18, 3, 7), (57, 13, -.75, 27, 5)]}


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'mx_lateafternoon', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        far_wood(T, art)
        ground(T, art)
        tree(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    petals(T, art, p)
    B, C, G = Tones(), Tones(), Tones()
    fist = seller(B, art, p, True)
    grip = child(C, art, p)
    a, b = size(art)
    loose = at_pose(LOOSE[art], p)
    bunch(G, art, *fist)
    if loose is None:
        q = SLOT[art]
        thread(T, knot(fist[0] + q[0], fist[1] + q[1], b), (fist[0], fist[1] - 2))
        balloon(T, fist[0] + q[0], fist[1] + q[1], q[2], a, b)
    else:
        kx, ky = knot(*loose, b)
        does = at_pose(CHILD_DOES, p)
        if does in ('reach', 'pull', 'haul', 'hold', 'give') and p >= 12:
            thread(T, (kx, ky), grip)
            thread(T, grip, (grip[0], min(PLAN[art]['foot'] - 2, ky + 20)))
        elif p >= 24 or p == 0:
            thread(T, (kx, ky), (kx - 5, ky + 8), -1)
        else:
            thread(T, (kx, ky), (kx + (2 if p < 9 else 1 if p == 9 else 0), ky + 20), 1 if p > 9 else 0)
        balloon(T, *loose, SLOT[art][2], a, b)
    # strings and the balloons over and behind the seller, then the person, then the lowest balloons over the hair
    stack(T, G)
    stack(T, B)
    for q in OVER[art]:
        balloon(T, fist[0] + q[0], fist[1] + q[1], q[2], a, b)
    stack(T, C)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'balloon seller')


if __name__ == '__main__':
    skies = {'late afternoon': [(y, pk.shade('mx_lateafternoon', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
