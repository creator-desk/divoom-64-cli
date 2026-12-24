"""cedar-falls-petit-jean: a tall ribbon of water drops into a round sandstone canyon on Petit Jean Mountain while two hikers look up from a small wooden bridge; Arkansas, on a 64x64 LED panel.

The picture. A November morning at the bottom of the canyon, seen from beside the outlet stream, a little off to the right of the fall. The wall is a hollow: beds of sandstone lean out over one
another, bend round from close by us on the left, back behind the fall and forward again on the right, where they break off against open sky. Low sun lies on the rim, on the left of the wall and on the
broken end, buff and rust, with copper oaks and gold hickories along the edge. Under a slanting line of shadow the bowl is blue green, black and wet beside the water. The ribbon leaves a notch in the
rim, draws in, strikes a ledge, comes apart and lands among fallen blocks in a dark green pool. One shaft of sun comes in over the broken end and lights the mist at its foot. A dark ledge hangs over
our heads at the top left. A plank bridge on log beams, with one rail, crosses the outlet from the right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). One hiker (yellow jacket, plum pack) points up at the fall, lowers the arm, leans it on the rail and later points again; the
other (teal cap, red jacket, navy pack) looks up, then down at the water. A gust lets leaves go from the rim and they spiral down the whole height. Leaves ride once along the pool's eddy and slip away
under the bridge. The fall runs in uneven pulses, the mist swells and thins in the shaft, and a phoebe flits from the rock in the pool to a fallen block and back.

How the loop closes. The water slides by whole lengths of its own pattern and its pulses by whole waves; mist and shaft swell once. Each leaf on the water ends a loop where the leaf ahead of it began;
the last one goes off the bottom of the panel, and the first place is hidden behind the hiker in red, where a leaf from the rim has come down meanwhile. The other falling leaves go in behind the
blocks or the hikers, into the white water or past the bottom edge. The hikers are back in their first pose and the bird is back on its rock.

The face. Plain sky holds the clock. The canyon lies lower and turns a little: the near end of the wall climbs the left side column, the notch is on row 28, and nothing at x 10-54 above row 28 changes.

The place. Cedar Creek falls some 29 m (95 ft; some sources give 90) over thick Hartshorne sandstone, with dark shale under it, into a canyon ringed with cliffs. The real footbridge crosses Cedar Creek
about a kilometre downstream; here one like it stands at the pool's outlet.

Scale. One pinhole camera per version, the eye 4.2 m over the pool. Art: f = 70 px a metre at 1 m, horizon on row 43; the fall 51 m away (1.4 px a metre: 29 m on 40 rows). The bridge is 1.2 m wide, its
deck 2.1 m over the water, 11-12 m away (6 px a metre); an adult of 1.7 m is 10 rows and is drawn 12, 13 with a cap, so that the face reads. Beside the fall the same adult would be under 3 rows. Face:
f = 40, horizon on row 49, the fall on 22 rows, the bridge under 7 m away, the hikers the same. The phoebe, 0.17 m, is drawn 5 rows, true for about 2 m from the eye.

The ar_* ramps, the text pair, `Tones`, `poly`, `shifted`, `curve`, `vn`, `tidy` and `beat` are those of the series' opener (hawksbill_crag.py); the ar_cedar_* ramps, `Bowl`, `wall`, `beam`, `fall`,
`run`, `mist`, `pool`, `boulder`, `bridge`, `afloat`, `airborne` and the hikers are this picture's own."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cedar-falls-petit-jean'
FRAMES, SPEED = 48, 200
META = {"title": "Cedar Falls", "category": "nature",
        "description": "A tall ribbon of water drops into a round sandstone canyon on Petit Jean Mountain, red leaves turning on the pool, two hikers looking up from a small wooden bridge. "
                       "#arkansas #waterfall #pixelart"}
TEXT = ('#081640', '#4C0C2A')          # the series' dark pair, for pale morning skies

pk.register_ramps({
    'ar_day': pk.make_ramp(['#33527A', '#5880A6', '#86AAC6', '#B6CBD2', '#E8DCC0', '#FFF1D2']),
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    'ar_hickory': pk.make_ramp(['#2A2440', '#5C3E48', '#A06C38', '#D2A038', '#F2CC64', '#FFF0B4']),
    'ar_far': pk.make_ramp(['#3E5074', '#5F7494', '#8A93A4', '#B89C90', '#DEB68E', '#F8DEB4']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_leaf': pk.make_ramp(['#2C1C2A', '#5C3230', '#965030', '#CE8038', '#F0B45C', '#FFE6A6']),
    'ar_bluff': pk.make_ramp(['#24263C', '#444860', '#6E6C76', '#A2947E', '#D8C098', '#FCEBC4']),
    'ar_stain': pk.make_ramp(['#1A1824', '#36303A', '#64463C', '#966240', '#C49260', '#EACA98']),
    'ar_lichen': pk.make_ramp(['#26323A', '#46584E', '#707E62', '#9CA67C', '#C8CC9E', '#EEECC8']),
    'ar_pool': pk.make_ramp(['#0E1E28', '#1C383E', '#38585A', '#64807A', '#A2B2A0', '#E2E2CA']),
    'ar_foam': pk.make_ramp(['#3A5068', '#688496', '#9CB2B8', '#CCD6D0', '#EEEADA', '#FFFAEA']),
    'ar_wood': pk.make_ramp(['#1A1622', '#382C32', '#5E4A40', '#8C6E50', '#BE9C6E', '#ECD4A2']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'ar_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    # this canyon's own: rock in open shade, blue green, taking the sky's light; the sunlit sandstone, rust in its hollows and buff on its faces; the plunge pool, dark bottle green
    'ar_cedar_shade': pk.make_ramp(['#0A1420', '#16303C', '#2C5058', '#4E7476', '#86A29A', '#C6D2C0']),
    'ar_cedar_rock': pk.make_ramp(['#2E2036', '#5E3A3C', '#965C44', '#C4925E', '#E6C48E', '#FFEDC8']),
    'ar_cedar_pool': pk.make_ramp(['#071A1E', '#0E3430', '#1C5646', '#3E7C62', '#86AC8A', '#D6E2C4']),
    # red and copper leaves in blue shade: plum, crimson, copper
    'ar_cedar_leaf': pk.make_ramp(['#2C1428', '#641A2E', '#A82E2C', '#DC5A30', '#F49A4C', '#FFDC9C']),
})
FINE = ('ar_day', 'ar_far', 'ar_foam', 'ar_cedar_pool')   # quarter steps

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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



# ---- the canyon in metres

EYE = 4.2                              # the eye, metres over the pool
DECK = 2.1                             # the bridge's deck over the water

# Each version: f and horizon of its camera; the canyon wall's distance at some columns (a hollow: farthest behind the fall, near at both sides), the rim's height over the pool there, and
# how far down the sun reaches on it; the fall's column.
PLAN = {
    True: dict(f=70.0, h=43, wall=[(-2, 21), (4, 26), (10, 34), (17, 44), (25, 51), (32, 52), (39, 51), (46, 48), (52, 43), (58, 36), (66, 29)],
               rim=[(-2, 33), (20, 30), (25, 29.2), (31, 29.2), (34, 30.4), (40, 29.4), (46, 29.0), (66, 28)],
               sun=[(-2, 8), (8, 12.5), (16, 16.5), (24, 19.5), (32, 23), (38, 26), (43, 30), (66, 40)],
               prow=[(-9, 80), (4, 70), (7, 63), (9, 58), (12, 55), (16, 53), (22, 51), (31, 50)],
               fall=28, bridge=(31, 11.9, 66, 11.0), sky=[(0, 3.6), (6, 4.6), (14, 6.0), (24, 7.4), (34, 8.4)]),
    False: dict(f=40.0, h=49, wall=[(-2, 19), (4, 25), (9, 33), (15, 43), (22, 50), (29, 52), (37, 51), (45, 47), (52, 41), (58, 35), (66, 28)],
                rim=[(-2, 33), (4, 30), (9, 27), (13, 27.5), (21, 29.2), (27, 29.2), (31, 30.4), (37, 29.4), (45, 28.0), (66, 27)],
                sun=[(-2, 9), (8, 13), (14, 17), (22, 20.5), (28, 23.5), (35, 26.5), (40, 30), (66, 40)],
                prow=[(-9, 80), (4, 68), (7, 61), (9, 56), (12, 53), (16, 51.5), (22, 50), (31, 49)],
                fall=24, bridge=(29, 6.9, 66, 6.4), sky=[(0, 2.9), (4, 3.1), (25, 3.4), (32, 5.0), (40, 7.2)]),
}


class Bowl:
    """The canyon's wall under one camera: for each pixel its distance Z, its height over the pool H and its way along the wall A, all in metres. Level beds bend with it."""

    def __init__(self, P):
        self.P, self.f, self.h = P, P['f'], P['h']
        col = np.arange(N) + 0.0
        z = curve(P['wall'], col)
        z = np.convolve(np.pad(z, 3, mode='edge'), np.ones(7) / 7, 'valid')
        X = (col - 31.5) * z / self.f
        a = np.concatenate([[0], np.cumsum(np.hypot(np.diff(X), np.diff(z)))])
        self.z, self.a = z, a
        self.Z = np.broadcast_to(z, (N, N))
        self.A = np.broadcast_to(a, (N, N))
        self.H = EYE + (self.h - YY) * self.Z / self.f
        self.per = self.f / self.Z                          # pixels a metre on the wall
        self.rim = curve(P['rim'], col)
        self.top = self.row(self.rim, z)
        self.foot = self.row(0.0, z)
        self.on = (YY >= np.round(self.top)) & (YY < np.round(self.foot))

    def row(self, y, z):
        return self.h - self.f * (y - EYE) / z

    def water(self):
        """The world (X, Z) of the water's surface at each pixel; huge at and above the horizon."""
        d = np.maximum(YY - self.h, 1e-3)
        z = self.f * EYE / d
        return (XX - 31.5) * z / self.f, z


# the sandstone from the rim down: each bed's foot (metres over the pool), how far it stands out over the one below (metres), its tone, how much rust is in it. Below 7 m the thin dark shale.
BEDS = [(27.2, 1.4, 0.9, 0.1), (25.4, 0.2, -0.6, 0.9), (21.8, 1.7, 0.7, 0.2), (20.6, 0.3, -1.0, 1.0), (16.2, 0.9, 0.2, 0.5), (13.0, 2.0, 0.5, 0.1), (11.6, 0.2, -0.8, 0.7), (7.2, 2.6, 0.1, 0.2),
        (5.4, 0.3, -1.6, 0.0), (3.6, 0.7, -1.0, 0.0), (1.8, 0.2, -1.5, 0.0), (-9, 0.0, -1.2, 0.0)]


def wall(T, B, P):
    """The canyon's wall: beds of unlike depth that lean out over one another, broken along their edges, gold and rust in the sun above a curved line of shadow, blue green below it."""
    H, A = B.H, B.A
    lit = H > curve(P['sun'], XX) + 2.4 * (vn(A, 0 * A, 7.0, 61) - 0.5) + 1.0 * (vn(A, 0 * A, 2.6, 62) - 0.5)
    end = np.round(np.interp(H, [h for h, _ in P['prow']], [c for _, c in P['prow']]))      # where the wall breaks off at the canyon's mouth, its beds seen end on
    under = np.zeros((N, N), bool)
    tone, rust = np.zeros((N, N)), np.zeros((N, N))
    top = np.full((N, N), 60.0)
    for i, (foot, out, tn, ru) in enumerate(BEDS):
        low = foot + 1.5 * (vn(A, 0 * A, 9.0, 11 + i) - 0.5)
        reach = out * np.clip(2.1 * vn(A, 0 * A, 6.5, 31 + i) - 0.35, 0, 1.6)      # where a bed has broken back, it throws no shade
        on = (H <= top) & (H > low)
        # the bed's face, broken by slanting joints into blocks that turn a little to and from the light
        block = np.floor((A + 0.5 * (H - low)) / (3.4 + 1.7 * (i % 3)) + 0.37 * i)
        turn = _hash(block, 0 * block + i, 5) - 0.5
        tone = np.where(on, tn + 0.9 * turn + 0.8 * (vn(A, H * 1.6, 3.0, 41 + i) - 0.5) + 1.5 * (vn(A * 0.22, H * 1.25 + 0.05 * A, 1.0, 53) - 0.5), tone)
        rust = np.where(on, ru, rust)
        crack = on & (np.abs(((A + 0.5 * (H - low)) / (3.4 + 1.7 * (i % 3)) + 0.37 * i) % 1.0) * (3.4 + 1.7 * (i % 3)) * B.per < 1.0) & (_hash(block, 0 * block + i, 6) > 0.45)
        tone = np.where(crack, tone - 1.3, tone)
        deep = np.maximum(reach * 0.75, 0.0) * B.per       # how many rows of shade the bed above lays on this one
        shade = (H <= low) & (H > low - deep / B.per) & (deep > 0.55)
        lip = on & (H < low + 1.0 / B.per) & (reach > 0.7)
        tone = np.where(lip, tone + 1.1, tone)
        under = (under & ~on) | shade
        end = np.where(on, end + np.round(1.2 * out), end)
        top = low
    B.on &= XX <= end
    B.on = np.where(YY < B.foot - 4, tidy(B.on), B.on)
    face = (XX > end - 2 - (tone > 0.4)) & (H > 9)          # the broken end faces the sun
    lit |= face
    self_dark = np.where(under, -2.0, 0.0)
    gold = np.where(rust + 0.7 * (vn(A, H, 5.0, 71) - 0.5) > 0.55, 4.7, 6.6)
    s_lit = gold + 1.15 * tone + 1.3 * self_dark
    cool = 4.0 + 1.0 * tone + 0.06 * (H - 10) + 0.7 * self_dark
    wet = np.exp(-((XX - P['fall']) / (4.0 + 0.10 * (26 - H).clip(0))) ** 2) * (H < 27.5)      # black and wet beside the water
    cool = cool - 2.1 * wet
    T.put(B.on, 'ar_cedar_shade', whole(cool, 2))
    T.put(B.on & lit, 'ar_cedar_rock', whole(s_lit - 2.4 * wet - 1.3 * face, 2))
    # small cedars and ferns that hold on along the ledges, and dark streaks where water seeps
    for x, y, n in TUFTS[P['f'] > 50]:
        for dx, dy, st in ((0, 0, 3.0), (1, 0, 4.4), (0, -1, 4.8), (-1, 0, 2.6), (1, -1, 5.6))[:n]:
            T.dot(x + dx, y + dy, 'ar_pine', st)
    for x, y, n in SEEPS[P['f'] > 50]:
        for j in range(n):
            if 0 <= y + j < N and T.step[y + j, x] >= 0:
                T.step[y + j, x] = max(0.8, T.step[y + j, x] - (1.8 if j < n * 0.6 else 1.0))


TUFTS = {True: [(15, 13, 4), (6, 19, 5), (35, 12, 3), (43, 24, 4), (12, 33, 3), (49, 32, 4), (38, 32, 2)], False: [(6, 24, 4), (14, 33, 3), (38, 34, 3), (46, 41, 4), (10, 42, 3)]}
SEEPS = {True: [(10, 13, 7), (11, 14, 4), (18, 16, 6), (4, 14, 8), (23, 11, 6), (37, 10, 5), (38, 10, 3), (45, 13, 7), (42, 27, 6)], False: [(3, 14, 6), (8, 27, 5), (13, 32, 5), (18, 32, 4), (31, 31, 4), (42, 33, 5)]}


def billow(T, cx, cy, r, name, base, seed, squash=0.85, sun=(0.70, -0.70)):
    """One leafy crown: a ragged dome, lit on the side the sun is on."""
    leaf = vn(XX, YY, 1.6, seed)
    d = np.hypot((XX - cx) / r, (YY - cy) / (squash * r))
    on = d < 0.74 + 0.60 * (leaf - 0.3)
    light = sun[0] * (XX - cx) / r + sun[1] * (YY - cy) / r
    T.put(on, name, whole(base + 2.1 * light + 1.8 * (vn(XX, YY, 1.4, seed + 7) - 0.5), 2))


def stroke(T, pts, name, step, width=1):
    """A limb through (x, row) points, `width` pixels thick."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for t in np.linspace(0, 1, n):
            for w in range(width):
                T.dot(x0 + (x1 - x0) * t + w, y0 + (y1 - y0) * t, name, step - 1.4 * w)


# crowns along the rim: (column, rows over the rim, radius, ramp, tone), and the trunks: (column, its lean, rows)
RIMWOOD = {
    True: [(11, 1.5, 3.2, 'ar_oak', 6.4), (15, 2.4, 3.0, 'ar_oak', 5.4), (19, 0.8, 2.4, 'ar_hickory', 6.2), (22, 0.0, 1.6, 'ar_oak', 5.0), (33.5, 0.2, 1.8, 'ar_oak', 6.2), (36.5, 2.4, 3.3, 'ar_oak', 6.8), (40.5, 1.3, 3.0, 'ar_hickory', 6.0),
           (43.6, 0.4, 2.2, 'ar_oak', 5.2), (47.2, 1.6, 3.2, 'ar_oak', 6.4)],
    False: [(12, 0.2, 2.0, 'ar_oak', 6.2), (15, 0.0, 1.6, 'ar_oak', 5.2), (18, 0.2, 1.7, 'ar_hickory', 6.0), (20.4, 0.0, 1.2, 'ar_oak', 5.0), (29.6, 0.0, 1.3, 'ar_oak', 6.0), (32.4, 0.6, 2.2, 'ar_oak', 6.6), (35.4, 0.6, 2.0, 'ar_hickory', 6.0),
            (38.2, 0.0, 1.5, 'ar_oak', 5.0), (43, 0.6, 2.2, 'ar_oak', 6.4), (46, 0.2, 2.0, 'ar_hickory', 5.6), (48.6, 0.0, 1.5, 'ar_oak', 5.6)],
}
# and the woods on the broken slope at the canyon's mouth: (column, row, radius, ramp, tone)
MOUTH = {
    True: [(63, 25, 3.0, 'ar_oak', 6.6), (58.5, 29, 3.0, 'ar_hickory', 6.2), (62.5, 31, 3.6, 'ar_oak', 5.6), (57, 33.5, 2.8, 'ar_oak', 6.0), (61, 36.5, 3.4, 'ar_oak', 4.6), (56.5, 38, 2.6, 'ar_oak', 3.8), (63, 40.5, 3.0, 'ar_hickory', 4.2)],
    False: [(62, 35.5, 2.6, 'ar_oak', 6.6), (57.5, 38, 2.4, 'ar_hickory', 6.2), (62.5, 40, 3.0, 'ar_oak', 5.6), (55.5, 41.5, 2.0, 'ar_oak', 6.0), (60, 43.5, 2.8, 'ar_oak', 4.6), (59, 39.5, 2.4, 'ar_oak', 5.2), (63, 45, 2.6, 'ar_hickory', 4.2)],
}


def rimwood(T, B, art):
    """Small oaks and hickories along the rim, gold in the low sun."""
    for i, (x, up, r, name, base) in enumerate(RIMWOOD[art]):
        c = int(np.clip(round(x), 0, 63))
        y = B.top[c]
        if art and up >= 1.6:                              # a trunk shows under the taller ones
            stroke(T, [(x + 0.4, y), (x, y - up)], 'ar_bark', 3.0)
        billow(T, x, y - up - 0.35 * r, r, name, base, 100 + i)
    for i, (x, y, r, name, base) in enumerate(MOUTH[art]):
        billow(T, x, y, r, name, base, 130 + i)


def far_side(T, B, P, art):
    """The other side of the canyon, beyond its mouth on the right: wooded slopes in gold haze."""
    for lift, amp, scale, seed, step in ((12.5, 5.0, 11.0, 3, 6.9), (7.5, 4.5, 8.0, 9, 5.9)):
        crest = P['h'] - lift * (P['f'] / 70.0) ** 0.6 - amp * (vn(XX, 0 * XX, scale, seed) - 0.5) + 0.10 * (XX - 45)
        T.put(YY >= np.round(crest), 'ar_far', whole(step + 0.9 * (vn(XX, YY, 2.2, seed + 1) - 0.5) - 0.05 * (YY - crest), 4))


def boulder(T, cx, foot, w, h, seed, tone=4.0, ramp='ar_cedar_shade', lean=0.0):
    """A fallen block: a lit slanting top, a front face and a dark side, broken corners."""
    x, y = XX - cx, foot - YY                              # y up from its foot
    rough = 0.9 * (vn(XX, YY, 2.2, seed) - 0.5)
    left, right = -w / 2 + rough + 0.18 * y, w / 2 + rough - 0.12 * y
    head = h + lean * x + rough * 0.8 - 0.9 * (np.abs(x) > 0.40 * w)
    on = (x >= left) & (x <= right) & (y >= 0) & (y <= head)
    on = tidy(on)
    s = np.full((N, N), tone - 1.1)
    s = np.where(x + 0.5 * y > w * 0.20, tone + 0.1, s)     # the face turned to the open sky on the right
    s = np.where(y > head - max(1.0, 0.30 * h) - 0.12 * x, tone + 1.8, s)
    s = np.where(y < 0.9, tone - 2.0, s)
    T.put(on, ramp, whole(s + 0.6 * (vn(XX, YY, 1.8, seed + 3) - 0.5), 2))
    return on


# the fallen blocks at the fall's foot, back ones first: (column from the fall, rows below the wall's foot, width, height, tone, lean)
BLOCKS = {
    True: [(-15, 2.0, 9, 6, 3.4, 0.15), (13, 0.6, 9, 6, 3.4, -0.1), (-7, 1.4, 8, 5, 3.6, 0.2), (7, 1.0, 6, 4, 4.0, -0.25), (-20, 5.0, 10, 7, 3.0, -0.1), (-2, 2.2, 5, 3, 3.4, 0.2), (4, 2.8, 4, 2, 3.8, 0.0)],
    False: [(-13, 1.6, 7, 5, 3.4, 0.15), (11, 0.6, 7, 4, 3.4, -0.1), (-6, 1.0, 6, 4, 3.6, 0.2), (5.5, 0.8, 4.5, 3, 4.0, -0.25), (-18, 4.0, 9, 6, 3.0, -0.1), (-1.5, 1.6, 4, 2, 3.4, 0.2)],
}


def blocks(T, B, P, art):
    y0 = B.foot[P['fall']]
    for i, (dx, dy, w, h, tone, lean) in enumerate(BLOCKS[art]):
        boulder(T, P['fall'] + dx, round(y0 + dy), w, h, 300 + 5 * i, tone, lean=lean)


def overhang(T, art):
    """The near ledge over our heads, at the top left: its dark underside and the broken edge that catches the sun."""
    pts = [(-1, -1), (21, -1), (19.5, 1), (15, 2.4), (13.6, 4.2), (9, 5.0), (7.4, 7.6), (3.6, 8.6), (2.2, 11.5), (-1, 12.5)] if art else \
          [(-1, -1), (10, -1), (9.4, 1.4), (6.6, 2.6), (5.6, 5.0), (3.4, 5.8), (2.4, 8.4), (-1, 9.4)]
    on = poly(pts)
    layer = (YY + 0.35 * XX) % 4.3
    T.put(on, 'ar_cedar_shade', whole(2.0 + 1.5 * (vn(XX + 0.8 * YY, YY * 1.7, 3.6, 81) - 0.5) - 1.2 * (layer < 1), 2))
    edge = on & ~shifted(on, 0, -1)
    T.put(edge, 'ar_cedar_rock', whole(3.0 + 2.6 * (vn(XX, YY, 3.0, 83) - 0.3), 2))


# ---- the bridge

def bridge(T, P, front=False):
    """A plank footbridge on two log beams, the right end nearer: the deck's lit top, its edge, the beams' shade, and one handrail on posts along the far side, behind the hikers."""
    x0, z0, x1, z1 = P['bridge']
    f, h = P['f'], P['h']
    z = np.interp(XX, [x0, x1], [z0, z1])
    near, far = h + f * (EYE - DECK) / z, h + f * (EYE - DECK) / (z + 1.2)
    on = XX >= x0
    if not front:
        rail = np.round(h + f * (EYE - DECK - 0.75) / (z + 1.2))
        fr = np.round(far)
        for i, c in enumerate(POSTS[f > 50]):
            stroke(T, [(c, rail[0, c]), (c, fr[0, c])], 'ar_wood', 4.0 if i else 5.0, 1)
        T.put(on & (YY == rail), 'ar_wood', 7.4)
        T.put(on & (YY == rail + 1) & (vn(XX, YY, 2.0, 5) > 0.55), 'ar_wood', 4.6)
    top = on & (YY >= np.round(far)) & (YY < np.round(near) + 1)
    T.put(top, 'ar_wood', whole(6.8 + 1.4 * (_hash(np.floor((XX + 0.4 * YY) / 2), 0 * XX, 9) - 0.5), 2))
    T.put(top & ((XX + (YY > np.round(far)) * 1) % 4 == 0), 'ar_wood', 5.2)
    e = np.round(near) + 1
    T.put(on & (YY == e), 'ar_wood', 4.2)
    T.put(on & (YY == e + 1) & (XX > x0 + 1), 'ar_wood', 1.8)


POSTS = {True: (32, 42, 53, 62), False: (30, 40, 51, 61)}


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        B = Bowl(P)
        T = Tones()
        T.put(YY < N, 'ar_day', whole(np.interp(YY, [r for r, _ in P['sky']], [s for _, s in P['sky']]), 4))
        far_side(T, B, P, art)
        wall(T, B, P)
        rimwood(T, B, art)
        _STILL[art] = (P, B, T)
    return _STILL[art]


# ---- the water

def run(x, y, p, seed, tall=12, speed=3, wide=1.3):
    """Smooth noise in long upright streaks that slide down `speed` rows a pose and come round whole in one loop."""
    n = speed * BEATS // tall
    fx, fy = x / wide, (y - speed * p) / tall
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    ty = ty * ty * (3 - 2 * ty)
    v = [[_hash(x0 + i, (y0 + j) % n, seed) for i in (0, 1)] for j in (0, 1)]
    return (v[0][0] * (1 - tx) + v[0][1] * tx) * (1 - ty) + (v[1][0] * (1 - tx) + v[1][1] * tx) * ty


def beam(P, B):
    """The one shaft of sun, 0..1 at each pixel: in over the broken end of the wall on the right, down to the foot of the fall, a little wider as it goes."""
    y1 = B.foot[P['fall']]
    k = 0.62 if P['f'] > 50 else 1.05
    c = P['fall'] + 1.0 + (y1 - YY) * k
    half = (4.4 if P['f'] > 50 else 3.4) + 0.03 * (YY - 10)
    return np.clip((half + 1.2 - np.abs(XX - c) / np.hypot(1, k) * 1.15) / 2.4, 0, 1) * (YY < y1 + 3)


def fall(im, P, B, p):
    """The ribbon: it leaves the notch in one sheet, draws in as it gains speed, strikes a ledge two thirds of the way down, spreads and breaks on the blocks. Fuller and thinner pulses run down it."""
    c = P['fall']
    y0, y1 = np.round(B.top[c]) - 1, np.round(B.foot[c]) + 1
    big = P['f'] > 50
    u = (YY - y0) / (y1 - y0)
    k = 1.0 if big else 0.74
    mid = c + 0.5 + curve([(0, 0.0), (0.3, 0.4), (0.6, 0.4), (0.68, -0.3), (1, -0.6)], u) * (1 if big else 0.9)
    half = k * curve([(0, 2.7), (0.05, 2.6), (0.14, 2.3), (0.34, 1.8), (0.58, 2.1), (0.66, 3.0), (0.74, 3.0), (0.88, 4.2), (1.0, 6.0)], u)
    pulse = np.sin(2 * np.pi * (1.3 * u - 3 * p / BEATS)) + 0.5 * np.sin(2 * np.pi * (2.1 * u - 5 * p / BEATS) + 1)
    x = XX + 0.5 - mid
    edge = run(np.sign(x) * 3.0 + 0 * YY, YY, p, 7, tall=8, speed=2, wide=1.0) - 0.5
    half = half + (0.35 * pulse + (1.1 + 2.4 * ease((u - 0.6) / 0.15)) * edge) * np.clip(u * 3, 0, 1) * k
    half = np.maximum(half, 1.35 * k + 0.35)             # it thins, and never breaks off
    on = (YY >= y0) & (YY <= y1)
    cover = np.clip(half - np.abs(x) + 0.5, 0, 1) * on
    body = run(XX, YY, p, 3)
    thin = np.clip((body - 0.16) / 0.20, 0.55, 1)          # where the rock shows through
    torn = np.clip((run(XX, YY, p, 13, tall=8, speed=2, wide=1.2) - 0.30) / 0.16, 0.12, 1)      # under the ledge it is torn into strands
    cover = np.where(u > 0.10, cover * np.where(u > 0.70, torn, thin), cover)
    lit = np.clip((B.H - curve(P['sun'], XX)) / 1.5, 0, 1)
    shaft = beam(P, B)
    s = 5.9 + 2.2 * (body - 0.4) + 1.9 * np.maximum(lit, 0.85 * shaft) + 0.35 * pulse
    s = np.where(YY <= y0 + 1, 9.0, s)
    s = np.where((np.abs(u - 0.68) < 0.03) & (x < 0.5), s + 1.2, s)      # it strikes the ledge on its left side
    a = np.round(cover * 4)[..., None] / 4
    im[:] = im * (1 - a) + colours('ar_foam', whole(np.clip(s, 3.6, 9.4), 2)) * a


def mist(im, P, B, p):
    """Mist out of the foot of the fall: it climbs, leans to the right and thins; blue in the shade, cream where the shaft of sun lies in it. It swells once a loop."""
    c, y1 = P['fall'], B.foot[P['fall']]
    big = P['f'] > 50
    k = 1.0 if big else 0.66
    grow = 0.80 + 0.20 * np.cos(2 * np.pi * (p - 4) / BEATS)
    up = (y1 + 1 - YY) / (15.0 * k * grow)
    x = (XX - c - 3.2 * np.clip(up, 0, 2)) / k
    grain = run(XX * 0.24, -YY, -p, 17, tall=8, speed=1, wide=1.0)
    grain = 0.5 * grain + 0.5 * vn(XX + 3 * np.sin(2 * np.pi * p / BEATS), YY + 2 * np.cos(2 * np.pi * p / BEATS), 4.0, 19)
    a = np.exp(-(x / (6.5 + 3.0 * np.clip(up, 0, 1.5))) ** 2) * np.clip(1.05 - up, 0, 1) ** 0.8 * (up > -0.25)
    a = np.clip(a * (0.15 + 1.15 * grain), 0, 0.72)
    shaft = beam(P, B)
    a = np.clip(a * (0.72 + 0.55 * shaft) + 0.10 * shaft * grow * (YY > B.top) * (up < 2.4), 0, 0.9)
    a = np.round(a * 8)[..., None] / 8
    im[:] = im * (1 - a) + colours('ar_foam', whole(4.7 + 3.4 * shaft, 2)) * a


def pool(T, B, P, p):
    """The plunge pool: dark bottle green, the blue shade of the wall in it, white broken water at the fall's foot and level ripples going out from it."""
    y0 = np.round(B.foot)
    m = YY >= y0
    c, yf = P['fall'], B.foot[P['fall']]
    k = 1.0 if P['f'] > 50 else 0.72
    d = np.hypot((XX - c) / k, (YY - yf) * 3.0 / k)
    deep = 3.7 + 1.6 * (vn(XX + 0.5 * np.sin(2 * np.pi * p / BEATS + YY), YY * 3.2, 6.0, 21) - 0.5) - 0.06 * (YY - yf)
    wave = np.sin(2 * np.pi * (d / 7.0 - 4 * p / BEATS)) + 1.3 * (vn(XX, YY * 2, 3.0, 27) - 0.5)
    s = deep + np.where(wave > 0.75, 2.0, 0) * np.clip(1.25 - d / 30, 0, 1)
    sheen = np.exp(-((XX - c + 1) / (4.5 * k)) ** 2) * np.clip(1 - (YY - yf) / (11 * k), 0, 1)      # the fall's own light, broken into level dashes
    s = s + np.where(vn(XX + (p // 2) % 16 * 0, YY * 4 + 0.0, 2.6, 33) + 0.12 * np.sin(2 * np.pi * (p / BEATS * 2 + YY * 0.37)) > 0.46, 4.2, 0.6) * sheen
    T.put(m, 'ar_cedar_pool', whole(np.clip(s, 1.2, 9), 4))
    foam = m & (d + 5.0 * (vn(XX + 1.5 * np.sin(2 * np.pi * p / BEATS), YY * 2.0, 2.2, 37) - 0.5) < 8.0)
    T.put(foam, 'ar_foam', whole(7.6 - 0.35 * d + 1.0 * (vn(XX, YY, 1.7, 39) - 0.5), 4))


def bank(T, art):
    """The rocks the bridge's near end rests on, and a low one standing in the pool, with fallen leaves on them."""
    for i, (cx, foot, w, h, tone, lean) in enumerate(BANK[art]):
        on = boulder(T, cx, foot, w, h, 500 + 7 * i, tone, lean=lean)
        T.put(shifted(on, 0, 1) & ~on & (YY > foot - 1), 'ar_cedar_pool', 1.4)
    for x, y0, n, st in LITTER[art]:
        T.dot(x, y0, n, st)
        T.dot(x + 1, y0, n, st - 1.2)


BANK = {True: [(33, 59, 8, 3.6, 4.0, 0.0), (26.5, 61, 9, 5.0, 4.4, 0.12), (33.5, 64, 9, 4.6, 3.8, -0.1), (6.5, 61, 11, 3.0, 4.6, 0.05)],
        False: [(31, 63, 8, 3.6, 4.0, 0.0), (24.5, 64, 8, 4.4, 4.4, 0.12), (5.5, 63, 10, 2.6, 4.6, 0.05)]}
LITTER = {True: [(25, 58, 'ar_leaf', 6.4), (28, 57, 'ar_cedar_leaf', 5.4), (33, 61, 'ar_leaf', 5.6), (9, 59, 'ar_leaf', 6.0)],
          False: [(23, 61, 'ar_leaf', 6.4), (26, 61, 'ar_cedar_leaf', 5.4), (8, 61, 'ar_leaf', 6.0)]}


# ---- leaves

# on the water: a chain of places. In one loop each leaf goes on to the next one's place: once round the eddy, then down the stream, under the bridge and off the panel
CHAIN = {True: [(39, 53.0), (34, 54.6), (25, 54.9), (19, 53.4), (15, 53.0), (12.6, 54.2), (15.5, 55.8), (21, 56.2), (33, 57.0), (38, 59.6), (42, 61.6), (47, 65.5)],
         False: [(36, 54.6), (30, 56.2), (21, 56.6), (16, 55.4), (12.6, 55.6), (11.4, 57.0), (14, 58.4), (21, 58.2), (30, 59.6), (33, 62.4), (36, 66)]}
# in the air: (column and row it lets go, column and row it comes to, how wide it swings, start pose, how many poses it is in the air, its layer: 0 behind the blocks, 1 behind the hikers, 2 nearest us)
FALLING = {True: [(23, 7, 39, 53, 4.0, 3, 20, 1), (20, 8, 9, 50, 3.4, 5, 19, 0), (36, 5, 52, 51, 3.0, 6, 19, 1), (17, 8, 27, 49, 2.6, 9, 20, 0), (48, 4, 62, 65, 2.6, 2, 24, 2)],
           False: [(19, 29, 37, 55, 3.4, 3, 17, 1), (16, 29, 4, 55, 2.8, 5, 15, 0), (33, 29, 52, 55, 2.6, 6, 16, 1), (13, 29, 23, 52, 2.2, 9, 15, 0)]}


def afloat(T, B, art, p):
    pts = CHAIN[art]
    q = p / BEATS
    y0 = np.round(B.foot)
    for i in range(len(pts) - 1):
        a, b = pts[max(i - 1, 0)], pts[i]
        c, d = pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        x, y = (0.5 * (2 * b[j] + (c[j] - a[j]) * q + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * q * q + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * q ** 3) for j in (0, 1))
        x, y = int(np.floor(x + 0.5)), int(np.floor(y + 0.5))
        if 0 <= x < N - 1 and 0 <= y < N and T.name[y, x] in (T.index('ar_cedar_pool'), T.index('ar_foam')) and y >= y0[x]:
            wide = 1 if (p // 4 + i) % 3 else 0            # it turns: broadside, then end on
            T.dot(x, y, 'ar_cedar_leaf', 5.4)
            T.dot(x + wide, y, 'ar_cedar_leaf', 5.4 if not wide else 7.0)


def airborne(T, art, p, layer):
    for i, (x0, y0, x1, y1, swing, start, long, at) in enumerate(FALLING[art]):
        q = (p - start) % BEATS
        if q >= long or at != layer:
            continue
        t = q / long
        a = 2 * np.pi * (2.5 * t + 0.21 * i)
        x = x0 + (x1 - x0) * t + swing * np.sin(a) * min(1, 4 * t) * min(1, 5 * (1 - t) + 0.05)
        y = y0 + (y1 - y0) * (0.75 * t + 0.25 * t * t) + 0.9 * np.cos(a) * min(1, 4 * t) * min(1, 4 * (1 - t))
        x, y = int(round(x)), int(round(y))
        flat = np.sin(a) * np.cos(a) > -0.1
        T.dot(x, y, 'ar_cedar_leaf', 7.2)
        T.dot(x + (1 if flat else 0), y + (0 if flat else 1), 'ar_cedar_leaf', 5.6)


# ---- the hikers and the bird

# both look left, toward the fall; three-quarter heads, the front of the face lit by the open sky
# the pointing one's arm is 4.3 to 4.7 px from shoulder over elbow to hand in every pose, the other's 4.2
A_BODY = ['....yYYbb...', '.ss.YYybBb..', '..YYyYybBb..', '....YYybb...', '....ppp.....', '....pPpp....', '...ff.ff....']
A_HEAD = ['....hhhh....', '...hhhhhh...', '...nSShhh...', '...nenShh...', '....nSs.....']
A_UP = ['.....hhhh...', '....Shhhhh..', '...nenShhh..', '...nnSShh...', '....SSs.....']
HIKER_A = {
    'lean': A_HEAD + A_BODY,
    'look': A_UP + A_BODY,
    'half': A_UP[:4] + ['.s..SSs.....', '.sY.YYYbb...', '..YYYYybBb..', '...yYYybBb..', '....YYybb...'] + A_BODY[4:],
    'point': ['.....hhhh...', '....Shhhhh..', 's..nenShhh..', '.s.nnSShh...', '..YYSSs.....', '...YYYYbb...', '....YYybBb..', '....YYybBb..', '....YYybb...'] + A_BODY[4:],
}
B_BODY = ['..rRRgg.', '.rRRrgGg', '.rRRrgGg', '.rRRrgg.', '.sddd...', '..dDd...', '.ff.ff..']
HIKER_B = {
    'stand': ['...KKk..', '..kKKKk.', '.wwwwww.', '.SSStqq.', '.SeStq..', '..SSt...'] + B_BODY,
    'up': ['....KKk.', '...kKKKk', '.wwwwwwk', '.SeStqq.', '.SSStq..', '..SSt...'] + B_BODY,
    'down': ['........', '...KKk..', '..kKKKk.', '.wwwwww.', '.SSStqq.', '.SeStq..', '.rSStgg.'] + B_BODY[1:],
}
INK_A = dict(h=('ar_hair', 1.0), n=('ar_skin', 4.4), S=('ar_skin', 3.4), s=('ar_skin', 3.4), e=('ar_hair', 0.0), y=('ar_cloth_yellow', 4.0), Y=('ar_cloth_yellow', 5.6), b=('ar_cloth_plum', 3.2), B=('ar_cloth_plum', 5.0),
             p=('ar_denim', 3.4), P=('ar_denim', 4.6), f=('ar_bark', 2.0))
INK_B = dict(k=('ar_cloth_teal', 3.6), K=('ar_cloth_teal', 5.4), w=('ar_white', 7.0), q=('ar_hair', 4.6), S=('ar_skin', 7.6), t=('ar_skin', 6.4), s=('ar_skin', 7.0), e=('ar_hair', 0.6), r=('ar_cloth_red', 4.0),
             R=('ar_cloth_red', 5.4), g=('ar_cloth_navy', 3.6), G=('ar_cloth_navy', 5.4), d=('ar_bark', 3.4), D=('ar_bark', 4.8), f=('ar_bark', 1.4))
STORY_A = ['point'] * 7 + ['half'] + ['look'] * 3 + ['lean'] * 11 + ['look'] * 3 + ['half'] + ['point'] * 6
STORY_B = ['up'] * 10 + ['stand'] * 3 + ['down'] * 7 + ['stand'] * 3 + ['up'] * 9
STAND = {True: ((47, 55), (35, 55)), False: ((47, 60), (35, 60))}      # A's and B's left column and foot row


def hikers(T, art, p):
    (ax, ay), (bx, by) = STAND[art]
    T.sprite(HIKER_B[STORY_B[p]], bx, by, INK_B)
    T.sprite(HIKER_A[STORY_A[p]], ax, ay, INK_A)


# an eastern phoebe, grey brown with a pale breast; it flits from one block to another and back
BIRD = {'sit': ['....hh.', '...hhhk', '..bbbw.', '.bbbww.', 'tt.l...'], 'bob': ['....hh.', '...hhhk', '..bbbw.', 'tbbbww.', 't..l...'],
        'up': ['.bb....', '..bb...', 't.bbhh.', '.tbbhhk', '...ww..'], 'dn': ['....hh.', 't.bbhhk', '.tbbww.', '..bb...', '..b....']}
BIRD_INK = dict(h=('ar_bark', 4.8), k=('ar_iron', 0.6), b=('ar_bluff', 5.8), w=('ar_white', 8.0), t=('ar_bark', 4.4), l=('ar_iron', 1.0))
ROCKS = {True: ((2, 58), (15, 46)), False: ((1, 60), (12, 50))}      # the bird's left column and foot row on each rock


def bird(T, art, p):
    (x0, y0), (x1, y1) = ROCKS[art]
    if p < 11 or p >= 28:
        T.sprite(BIRD['bob' if p in (4, 5, 30) else 'sit'], x0, y0, BIRD_INK)
    elif p < 15:
        t = (p - 10) / 5
        T.sprite(BIRD['up' if p % 2 else 'dn'], x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - 7 * t * (1 - t), BIRD_INK)
    elif p < 24:
        T.sprite(BIRD['bob' if p in (18, 19) else 'sit'], x1, y1, BIRD_INK, flip=True)
    else:
        t = (p - 23) / 5
        T.sprite(BIRD['up' if p % 2 else 'dn'], x1 + (x0 - x1) * t, y1 + (y0 - y1) * t - 7 * t * (1 - t), BIRD_INK, flip=True)


def scene(art, p=0):
    P, B, S = still(art)
    T = S.copy()
    pool(T, B, P, p)
    afloat(T, B, art, p)
    glow = beam(P, B) * (0.82 + 0.18 * np.cos(2 * np.pi * (p - 4) / BEATS))
    T.lift(T.isa('ar_cedar_shade'), whole(1.7 * glow, 4))
    out = np.zeros((N, N, 3))
    T.lay(out)
    fall(out, P, B, p)
    R = Tones()
    airborne(R, art, p, 0)
    blocks(R, B, P, art)
    R.lift(R.step >= 0, whole(2.0 * glow, 2))
    R.lay(out)
    mist(out, P, B, p)
    R = Tones()
    overhang(R, art)
    bird(R, art, p)
    airborne(R, art, p, 1)
    bank(R, art)
    bridge(R, P)
    hikers(R, art, p)
    airborne(R, art, p, 2)
    R.lay(out)
    return out


def frame_at(p, art):
    return scene(art, p)


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '0A80 1480 2080 0C80 2E80 2C80 0D80 1B80 2780 1080 1380 1E80 1080 2280 2E80 1266 3C4C 3659 1280 0E80 1680 1380 2980 3580 1380 4180 3880 1580 1880 2380 1580 4580 3B80 1680 3080 3C80 1780 4980 3E80 1880 1280 1980 1880 4E80 4080 1A80 5280 4380 1A80 7F80 8A80 1C80 3886 437E 1C80 5680 4680 1EF3 2AD9 35D9 1F80 1680 1C80 2080 5B80 4A80 2180 408E 4A54 23D2 35B7 40B7 2480 6080 4D80 2680 4880 5180 269A 3B76 466E 27A2 5497 4B97 2980 6480 5080 29D6 4165 4BFD 2AE8 5B1B 506D 2C80 2580 3280 2CBB 5076 5880 2D89 697B 5489 2E80 3E80 6980 2F35 489F 5233 2F9E 624B 54B1 31AA 6E54 588C 3280 5880 4880 34C0 593F 606A 36C4 7237 5BB5 378F 2C2F 3320 38F1 4E73 5618 3A78 54D4 5BA5 3A80 2680 3880 3A80 451E 4CF8 3A80 7780 5E80 3A9B 5F98 4983 3B80 5080 7280 3B84 6677 5E88 3D8E 6276 677E 3EC3 5BD3 6348 40B0 79C2 63EB 4222 6F65 646C 4280 B380 AC80 4380 3880 3C80 44D7 6397 6901 4680 2D80 3980 4685 6B7A 6E80 4732 7E72 6893 48A1 54B2 5BBD 4920 6A80 5D25 49BB 5E64 64C9 4C69 6BAD 7038 4C80 3F80 3F80 4C80 6380 8580 4E23 7631 6E23 4E66 6605 6BE3 4E80 7480 7680 5080 7080 5B80 50CF 8024 6E71 5280 3480 3A80 5349 738F 75DF 5472 6A61 6EAE 5580 6A80 9480 5845 7029 739D 5A80 8C09 7629 5B26 7B1D 7C90 5C32 7647 78C6 5C8C 807C 7F8E 5E56 46EB 4DDA 5E7C 3A73 3C81 5E80 4A80 4080 5E80 4E80 4680 5E8E 8449 7876 5F5C 6CFF 7071 5F80 3880 7980 624D 836C 8279 6280 3F80 2C80 63CE 7C9D 7EEB 6522 750E 781C 6701 92E4 7F51 6949 8328 84EF 69A3 5737 4B67 6A6A 8B8C 8873 6A71 7AAF 7DB8 6C7F 4274 3E7E 6E65 7FE2 8102 6EA5 8D38 8A77 6F80 9580 B680 6FDE 86B4 8A11 7052 989D 8D80 70A4 8375 85AE 7356 9672 85E7 7480 A080 8080 7580 5C80 4880 7580 9A80 BA80 7593 89DB 8ACE 7978 8FE7 8ED8 7A80 3A80 3780 7A80 4B80 4080 7A80 A080 BE80 7AB0 973E 9273 7B34 87B5 87EE 7C80 5780 5280 7D2A 9F84 91B1 7E26 7B72 82A9 8080 A580 C280 80B6 6599 638E 81CC 9934 9751 827D 8FC9 8E75 8680 AA80 C680 8840 5486 4273 8857 9590 92D9 8880 3F80 3480 8880 5F80 5380 8903 A25E 9B46 8A99 6B9D 6504 8AAE 8262 851D 8C7A 9BBF 9890 8C80 6E80 5080 8E80 6180 A180 90CF B15F C937 9120 A209 9E41 9280 5280 3880 93A2 ABC5 A229 95D9 A5B0 A2A0 966A 5C8C 4466 9680 4880 3380 9880 7A80 5880 98BD B6A9 CA80 996D 8ADA 888F 9A80 AB0A A8B8 9DAF A503 9FBB 9E44 77AF 67EB A048 AFA0 ACBB A080 6C80 3880 A0DB BC12 CD49 A104 8F5E 89D2 A144 AB06 A462 A280 6A80 4A80 A280 9480 7E80 A480 52C9 3280 A4C8 AED4 A951 A580 8580 5F80 A658 B407 AE3B A807 7D3C 68BC AC15 AFA2 ABF0 AC6D 2A92 3264 AC80 7980 3880 ACC4 965D 8CAA AD0F B7D3 B07E AD80 7780 5180 AE28 C580 D023 AE80 6A80 4680 B203 BFD8 B549 B280 5CC6 3097 B280 9080 6680 B3E9 C3DB C3E2 B813 BC4D B2D5 B880 8480 5880 B980 8680 3880 BB55 C344 B8DD BB97 92F4 733A BBAF CD81 D139 BDF2 A104 8F27 BEB5 9145 6845 C03A CD40 CA4A C080 6580 2F80 C15C A823 91AA C273 B9A6 B0D9 C3D9 C93F BDD2 C480 9280 5E80 C611 9E7C 7907 C680 9380 3880 C82A ADFD 943E CA6B 7284 3680 CB63 5D2A 41D5 CB73 BF80 B366 CB9E D064 C42B CC18 9E59 6AE1 CC46 D61E D015 CD20 BE40 A1D0 CE80 4580 3B80 CE88 A8B0 7DB0 CF80 4F80 2F80 D0FF B505 988C D280 A080 3880 D41E C880 B65A D42F D51D C81E D480 9A80 3080 D490 DB62 D272 D4EC B168 858F D560 8080 3C6D D573 AB76 7686 D580 7780 5680 D6E2 BBBB 9D58 D880 8A80 5E80 DA36 DB7D CCF6 DA80 AB80 4380 DBA8 BBBF 8F22 DBDE C415 A2AB DDB7 E08E D567 DE6D CEC0 B90E DE80 9E80 7080 DE80 B880 8280 DF52 8E61 4261 DF88 DCD6 D22C E080 8280 4E80 E21D CAD1 A911 E280 B680 4E80 E2B8 C480 98FB E621 D7C2 BF64 E680 C480 8E80 E6B2 E59B D845 E880 7A80 3E80 E880 A780 7B80 EA80 9C80 4880 EC4E CEA4 9D11 EDBB EA10 DA49 EE80 AC80 6E80 EE80 B680 8C80 EF80 AC80 5A80 EF80 BC80 4580 F080 C9C0 61C0 F080 E880 D680 F212 EE12 DE12 F228 D859 ABBA F680 F280 E280 F8A0 E2B3 BAC1'.split()]).reshape(-1, 3)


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'canyon')


if __name__ == '__main__':
    skies = {'canyon morning': [(y, pk.shade('ar_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
