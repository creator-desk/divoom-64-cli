"""cairngorm-reindeer: a herd of reindeer crosses a snowy shoulder of the Cairngorms in pink light, a herder with a feed sack far ahead; United Kingdom, on a 64x64 LED panel.

The picture. An early January morning, the sun just up behind us and to the left. A loose line of reindeer walks to the right along a snowy shoulder of the hill and climbs on behind: near us a calf at the heel of its mother,
a grey-brown cow with small antlers, and a big dark male who has shed his; behind them, smaller and smaller up the slope to the right, a nearly white one, a grey-brown one, a dark one and a fawn one (the face leaves the
grey-brown one out). Far ahead a herder in a teal hill jacket carries a full pale feed sack over the far shoulder, one arm raised to hold its neck. Behind stands the plateau: broad, rounded, smooth with snow, two corries scooped out of it with blue shade inside, dark heather on the low ground where the
wind has cleared the snow. Snow that faces the sun is rose, snow that looks away is blue-violet. The sky away from a sun just up is blue at the foot, where the earth's own shadow still stands, with a rose band over it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The line walks on. At pose 8 a patch of heather comes to the cow; she stops, scrapes the snow twice with a fore hoof, lowers her muzzle to
the heather, breath smoking, lifts her head and trots two strides to catch up; the calf does the same two poses later. Then a thin veil of blown snow slides over the crest from left to right. Frame 0: all of them walking, her
head up.

How the loop closes. We walk along with the herd: the animals keep their places on the panel and the near ground goes by under them, 2 columns a pose and 64 columns, one panel, a loop, so the patch of heather comes back to the
very place it left and nobody leaves or turns back. When the cow stops she stays with the ground and so falls 16 columns behind; two trotting strides of 8 columns win them back. The farther animals
keep their places too: the prints under them slide left at about 1 column a pose, slower toward the right, and come round once a loop. The hills are still.

The walk. Four beats, near hind, near fore, far hind, far fore, each hoof down for three poses while the body passes over it (2 columns a pose, as the ground does) and lifted forward in the fourth. The trot goes in crossed pairs.

What the animals are like. Reindeer cows keep small antlers through the winter and big males shed theirs after the autumn rut, as the herd's own keepers and others write; the neck is thick and pale and carried low, the muzzle
short and blunt, the tail short and pale.

Scale. A reindeer is about 1.05 m at the shoulder and 1.8 long. Art: the cow 11 rows at the shoulder and 18 columns long (10 px a metre), the calf 8 rows, the male 10, the white one 7, then 6 to 4 rows; the herder 7 rows (4 px
a metre). The face has six of the seven animals at the same sizes; the hills are lower and the far line closer together.

The face. Clock and date stand on plain sky; the plateau begins at row 29 and nothing above row 28 moves.

Own here: the ramps uk_cairngorm_*, `massif` (a height field seen from in front, lit and shadowed, for rounded hills and corries), `legs` and `hooves` (a planted four-beat walk and a trot drawn from hip to hoof), `trail` and
`held` (who has fallen how far behind), `lay_animal` (a sprite with its long low-sun shadow), `furrow` and `slow` (trodden lines that go by), `things`, `breath`, `veil`. Copied from the opener (cotswold_frost.py): the uk_* ramps listed, TEXT, and the drawing helpers
from `beat` to `tidy`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cairngorm-reindeer'
FRAMES, SPEED = 48, 200
META = {"title": "Cairngorm Reindeer", "category": "nature",
        "description": "A herd of reindeer walks in a loose line over a snowy shoulder of the Cairngorms in pink light, a cow stopping to scrape for heather with her calf beside her, a herder with a feed sack far ahead. "
                       "#cairngorms #scotland #pixelart"}
# the series' dark text pair
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({
    # ---- the series' ramps used here, copied from the opener
    'uk_moor': pk.make_ramp(['#22202E', '#443A46', '#6C5648', '#9A7848', '#CCA460', '#F2D89C']),
    'uk_granite': pk.make_ramp(['#22242E', '#444854', '#70727A', '#A09C98', '#CEC4B4', '#F4EAD6']),
    'uk_reindeer': pk.make_ramp(['#201C2A', '#42383E', '#6A5A52', '#968470', '#C8B69C', '#F2E6D0']),
    'uk_cloth_teal': pk.make_ramp(['#0E2A4E', '#145A78', '#208E94', '#58BEB0', '#A6E0CC', '#ECF8EA']),
    'uk_cloth_navy': pk.make_ramp(['#0C1230', '#1A2650', '#304476', '#5C74A2', '#9CB0CC', '#E4EAEE']),
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    'uk_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    # ---- this design's own
    # the sky away from a sun just up: the earth's blue shadow low down (3-4), lilac (5-6), rose above it (7-8)
    'uk_cairngorm_sky': pk.make_ramp(['#384A78', '#5A70A2', '#8294C4', '#B4A2CA', '#E2ACBE', '#F8D0C0']),
    # heather under pink light: aubergine, dusky plum, russet rose on the lit tips
    'uk_cairngorm_heather': pk.make_ramp(['#2A2140', '#46304A', '#6A4652', '#94625E', '#C48C7C', '#ECC0A8']),
    # snow in pink light: blue-violet shade (1-4), lilac where the light grazes (5-6), rose (7-8), cream rose on the crests (9-10)
    'uk_cairngorm_snow': pk.make_ramp(['#232C58', '#3E4C88', '#6272B0', '#967CB4', '#DE8AA0', '#FFC8B8']),
})
FINE = ('uk_cairngorm_sky', 'uk_cairngorm_snow')   # quarter steps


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



SKY, SNOW, HEATH, HIDE, MOOR, ROCK = 'uk_cairngorm_sky', 'uk_cairngorm_snow', 'uk_cairngorm_heather', 'uk_reindeer', 'uk_moor', 'uk_granite'


# ---- the far hills: a height field, so that plateau, spurs and corries take the light as solid ground does

SUN = np.array([-0.66, 0.20, -0.72])      # toward the sun: behind us, to the left, low
SS = 4                                    # samples a pixel, each way


def massif(spec):
    """A Cairngorm plateau seen from the north: a height field in panel columns and rows. spec: base (the row of its foot), top [(column, height in rows)], deep (how far back its front slope
    runs), spurs [(column, width, how far it stands out)], corries [(column, depth, half-width, half-depth, floor height, steepness)]. Returns for each pixel the light on it (0-1; -1 no hill), how
    steep the ground is there and its height."""
    nx, nz = N * SS, 150
    X = (np.arange(nx) + 0.5) / SS
    Z = np.linspace(0, spec['deep'] * 1.5, nz)
    gx, gz = np.meshgrid(X, Z)
    top = curve_smooth(spec['top'], gx)
    out = sum(o * np.exp(-((gx - c - 0.16 * (gz - 8)) / w) ** 2) for c, w, o in spec['spurs'])
    t = np.clip((gz + out) / spec['deep'], 0, 1)
    H = top * np.sin(t * np.pi / 2) ** 1.25
    H = H + 0.9 * (vn(gx / 5.0, gz / 6.0, 1.0, 3) - 0.5) * np.sin(np.pi * np.clip(t, 0, 1)) * 1.6
    for cx, cz, rx, rz, floor, pw in spec['corries']:
        q = np.sqrt(((gx - cx) / rx) ** 2 + ((gz - cz) / rz) ** 2) + 0.10 * (vn(gx / 2.2, gz / 3.0, 1.0, 9) - 0.5)
        bowl = floor + (H - floor) * np.clip(q, 0, 1) ** pw
        H = np.where(q < 1, np.minimum(H, bowl), H)
    dz, dx = np.gradient(H, Z[1] - Z[0], X[1] - X[0])
    n = np.stack([-dx, np.ones_like(H), -dz], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    lit = np.clip(n @ SUN, 0, 1)
    # what stands between a place and the sun shades it
    s = SUN / np.hypot(SUN[0], SUN[2])
    dark = np.zeros_like(H, bool)
    ix, iz = np.meshgrid(np.arange(nx), np.arange(nz))
    for r in np.arange(1.0, 26.0, 0.75):
        jx = np.clip(np.round(ix + s[0] * r * SS).astype(int), 0, nx - 1)
        jz = np.round(iz + s[2] * r / (Z[1] - Z[0])).astype(int)
        ok = jz >= 0
        dark |= ok & (H[np.clip(jz, 0, nz - 1), jx] > H + s[1] * r + 0.25)
    lit = np.where(dark, 0.0, lit)
    steep = np.hypot(dx, dz)
    # look at it from in front, a little from above
    ny = N * SS
    L, S, Hh = (np.full((ny, nx), v) for v in (-1.0, 0.0, 0.0))
    front = np.full(nx, ny)
    row = (spec['base'] - H - 0.10 * gz) * SS
    for k in range(nz):
        r = np.clip(np.round(row[k]).astype(int), 0, ny)
        for i in np.nonzero(r < front)[0]:
            L[r[i]:front[i], i], S[r[i]:front[i], i], Hh[r[i]:front[i], i] = lit[k, i], steep[k, i], H[k, i]
            front[i] = r[i]
    f = lambda a: a.reshape(N, SS, N, SS)
    on = f(L >= 0).mean((1, 3))
    w = np.maximum(f(L >= 0).sum((1, 3)), 1)
    mean = lambda a: (f(a) * f(L >= 0)).sum((1, 3)) / w
    return np.where(on > 0.5, mean(L), -1.0), mean(S), mean(Hh)


def curve_smooth(pts, x):
    """A smooth line through (x, value) points, level at both ends."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h, m = xs[i + 1] - xs[i], np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i] + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


def far_hills(T, P):
    light, steep, high = massif(P['massif'])
    on = light >= 0
    grain = vn(XX / 1.6, YY / 1.3, 1.0, 21) - 0.5
    s = 2.3 + 6.7 * light ** 0.85 + 0.5 * grain
    s = np.where(s < 4.2, s, np.where(s < 6.2, s + 0.5, s))
    T.put(on, SNOW, whole(s, 2))
    rock = on & (steep > P['massif']['rock']) & (high > P['massif']['crag']) & (vn((XX + 0.5 * YY) / 1.7, YY / 2.4, 1.0, P['massif']['crag_seed']) > 0.50)
    bowl = on & (light < 0.32)                             # granite only inside the shaded headwalls, clear of their rims, so that no crag makes a horn on the skyline
    T.put(rock & bowl & shifted(bowl, 0, 2) & shifted(bowl, 1, 0) & shifted(bowl, -1, 0), SNOW, whole(0.9 + 1.6 * light + 0.8 * grain, 2))
    wind = vn(XX / 4.2, YY / 1.1, 1.0, P['massif']['wind_seed']) + 0.25 * (vn(XX / 1.3, YY, 1.0, 27) - 0.5)
    bare = on & (high < P['massif']['bare'] + 6 * (vn(XX / 6.0, YY / 2.0, 1.0, 25) - 0.5)) & (wind > 0.46)
    for x0, y0, x1, y1 in P['massif'].get('clear', ()):       # snow lies whole behind the white one's legs, so that they show
        bare &= ~((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1))
    T.put(bare, HEATH, whole(2.6 + 2.6 * light + 1.2 * grain + 1.0 * (wind < 0.56), 2))
    return on


# ---- the near shoulder

def shoulder(T, P):
    """The shoulder the herd walks along: smooth wind-packed snow, one long swell in front of another. Each swell rises toward us into the light, rose, and falls away behind its crest into blue shade."""
    n = vn(XX / 9.0, YY / 2.6, 1.0, 31) - 0.5
    for sw in P['swells']:
        top = curve_smooth(sw['line'], XX)
        d = YY - np.round(top)
        on = d >= 0
        s = np.interp(d + 2.2 * n * np.clip(d / 3, 0, 1), [a for a, _ in sw['tones']], [b for _, b in sw['tones']]) + sw.get('right', 0.0) * (XX / 63 - 0.5)
        T.put(on, SNOW, whole(s, 4 if sw.get('fine') else 2))


def sky(T, P):
    T.put(YY < N, SKY, whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))


PLAN = {
    True: dict(
        sky=[(0, 2.75), (6, 5.75), (9, 6.0), (15, 3.75), (22, 2.5)],
        massif=dict(base=38, deep=30, rock=1.15, crag=15.0, crag_seed=29, wind_seed=26, clear=[(2, 38, 15, 43)], bare=5.0,
                    top=[(-8, 20), (4, 22), (14, 22.5), (24, 22), (33, 19), (42, 18), (52, 17), (62, 13), (72, 9)],
                    spurs=[(1, 6.0, 6), (35, 9.0, 5), (56, 8.0, 5)],
                    corries=[(19, 22, 14.0, 15, 9.5, 3.0), (46, 22, 7.0, 8, 13.5, 2.0)]),
        swells=[dict(line=[(-4, 43), (10, 41.5), (24, 38), (40, 33), (52, 30.5), (64, 31)], tones=[(0, 8.75), (2, 7.75), (5, 6.75), (8, 5.25), (11, 3.75), (15, 2.9), (24, 2.6)]),
                dict(line=[(-4, 55), (14, 54), (34, 51.5), (50, 48), (64, 43.5)], tones=[(0, 8.5), (2, 7.75), (5, 7.0), (8, 5.0), (11, 3.25), (18, 2.25)])],),
    False: dict(
        sky=[(0, 3.5), (8, 5.0), (14, 5.75), (21, 5.0), (28, 3.75), (36, 2.5)],
        massif=dict(base=47, deep=22, rock=1.0, crag=10.0, crag_seed=32, wind_seed=45, bare=3.6,
                    top=[(-8, 13.4), (4, 14.8), (14, 15.2), (24, 14.8), (33, 12.8), (42, 12.0), (52, 11.4), (62, 8.6), (72, 6)],
                    spurs=[(1, 6.0, 4), (35, 9.0, 4), (56, 8.0, 4)],
                    corries=[(19, 17, 11.0, 10, 6.0, 3.5), (46, 16, 7.0, 6, 9.0, 2.0)]),
        swells=[dict(line=[(-4, 48.5), (10, 47), (24, 43.25), (40, 40), (52, 38), (64, 38.5)], tones=[(0, 8.75), (2, 7.75), (4, 6.75), (6, 5.25), (8, 3.75), (12, 2.9), (24, 2.6)]),
                dict(line=[(-4, 57.5), (14, 57), (34, 55), (50, 52), (64, 48.5)], tones=[(0, 8.5), (2, 7.5), (4, 6.5), (6, 4.5), (9, 3.0), (18, 2.25)])],
    ),
}


def land(art):
    P = PLAN[art]
    T = Tones()
    sky(T, P)
    far_hills(T, P)
    shoulder(T, P)
    return T






# ---- the reindeer, hand-drawn, facing right; the legs are drawn apart, from the hips to where each hoof stands
# a near antler, A far antler; e ear, H lit face, h face, k eye, m muzzle; n pale neck, N its shaded fringe; B lit back, b coat, d its shade; t the short pale tail

COW = {
    'walk': ['............a.....',
             '...........a...A..',
             '.........aa...A...',
             '..........a...A...',
             '...........a..A...',
             '............aA....',
             '.......BB...eHH...',
             '..BBBBBBBB.nHHkHH.',
             '.BBBBBBBBBnnnhhhhm',
             'tBbbbbbbBBnnnn.hmm',
             'tbbbbbbbbbnnnN....',
             '.dbbbbbbbbNNN.....',
             '..dd...dddN.......'],
    'mid': ['..................',
            '..................',
            '..................',
            '............a.....',
            '...........a...A..',
            '.........aa...A...',
            '.......BB.a...A...',
            '..BBBBBBBB.aaA....',
            '.BBBBBBBBBn.eHH...',
            'tBbbbbbbBBnnHHkH..',
            'tbbbbbbbbbnnnhhhhm',
            '.dbbbbbbbbNNNN.hmm',
            '..dd...dddN.......'],
    'graze': ['..................',
              '..................',
              '..................',
              '..................',
              '..................',
              '..................',
              '.......BB....a....',
              '..BBBBBBBB..a...A.',
              '.BBBBBBBBBn.a..A..',
              'tBbbbbbbBBnnaa.A..',
              'tbbbbbbbbbnnneAA..',
              '.dbbbbbbbbNnnHHH..',
              '..dd...dddNNnhkH..',
              '............Nhhh..',
              '..............hhm.',
              '...............mm.',
              '..................'],
}
CALF = {
    'walk': ['.....a.....',
             '.....a..A..',
             '......a.A..',
             '......eHH..',
             '.BBBB.nHkH.',
             'tBBBBBnnhhm',
             'tbbbbbnnn..',
             '.bbbbbbN...',
             '..d..dd....'],
    'mid': ['...........',
            '...........',
            '.....a.....',
            '.....a..A..',
            '.BBBB.a.A..',
            'tBBBBBeHH..',
            'tbbbbbnHkH.',
            '.bbbbbbnhhm',
            '..d..ddN...'],
}
BULL = ['..........e....',
        '......BB.nHHH..',
        '..BBBBBBnnnHkhh',
        '.BBBBBBBnnnnhhm',
        'tBbbbbbbnnnn.mm',
        'tbbbbbbbNNN....',
        '.dbbbbbbbNN....',
        '..dd..ddd......']
PALE = ['......a....',
        '.....a..A..',
        '.....a.A...',
        '......aHH..',
        '.BBBBnnHkh.',
        'tBBBBnnnhhm',
        'tbbbbbnnn..',
        '.bbbbbbn...',
        '..d..dd....']
FAR8 = ['......aA.',
        '....B.HH.',
        '.BBBBnnhh',
        'tBBBBnn.m',
        'tbbbbbn..',
        '..d..d...']
# the farthest, whole, in two poses of the walk: legs apart, legs together
FAR7 = [['.....a.',
         '.BBB.Hh',
         'tBBBnnh',
         '.bbbbn.',
         '.l..l..',
         'l.ll.l.'],
        ['.....a.',
         '.BBB.Hh',
         'tBBBnnh',
         '.bbbbn.',
         '.l..l..',
         '.l..l..']]
FAR6 = [['....a.a',
         '....aH.',
         '.BBnHhm',
         'tBbnn..',
         '.l.l...',
         'l.l.l..'],
        ['....a.a',
         '....aH.',
         '.BBnHhm',
         'tBbnn..',
         '.l.l...',
         '.l.l...']]


def coat(up=0.0, neck=8.2, face=0.0):
    """The colours of one animal: `up` steps lighter (or darker) in its coat, `neck` the step of its neck."""
    c = lambda s: (HIDE, min(9.6, max(0.4, s)))
    return dict(a=(HIDE, 1.2), A=(HIDE, 2.6), e=c(3.0 + up), H=c(4.6 + up + face), h=c(3.4 + up + face), k=(HIDE, 0.0), m=c(6.0 + 0.5 * up), n=c(neck), N=c(neck - 1.8), B=c(5.0 + up), b=c(3.8 + up), d=c(2.6 + up), t=c(8.8),
                l=c(2.0 + 0.6 * up), L=c(1.0 + 0.6 * up), o=(HIDE, 0.6))


GAIT = ((2, 0), (0, 0), (-2, 0), (0, 1))                       # a hoof's place under its hip, pose by pose, and how high: down for three poses while the body passes over it, then lifted forward
TROT = ((2, 0), (-2, 0), (-2, 1), (1, 1))


def hooves(gait, q):
    """The four hooves (near hind, near fore, far hind, far fore) at pose q: a walk in four beats, each hind hoof followed by the fore hoof on its side; or a trot in crossed pairs."""
    if gait == 'trot':
        return [TROT[(q + s) % 4] for s in (0, 2, 2, 0)]
    if gait == 'stand':
        return [(2, 0), (0, 0), (-2, 0), (0, 0)]
    return [GAIT[(q - s) % 4] for s in (0, 1, 2, 3)]


def legs(T, x, foot, hips, long, feet, ink, way=1, w=17, wide=2):
    """Four legs from the hips (columns of the sprite: hind, fore) down `long` rows to their hooves; the hind ones bend back at the hock, the far pair is darker and drawn first."""
    stride = 1.0 if long > 3 else 0.55                         # the farther ones step shorter, as their ground goes by slower
    order = ((2, hips[0] + 1, 'L', True), (3, hips[1] + 1, 'L', False), (0, hips[0], 'l', True), (1, hips[1], 'l', False))
    for i, hip, ink_, hind in order:
        off, up = feet[i][0] * stride, feet[i][1]
        n = long - up
        for j in range(n):
            u = j / max(1, long - 1)
            c = hip + off * u - (0.55 if hind and 0 < j < long - 1 else 0.0)
            last = j == n - 1
            for e in range(wide if last and not up and i < 2 else 1):
                cx = int(round(c)) + e
                T.dot(x + (cx if way > 0 else w - 1 - cx), foot - long + 1 + j, *ink['o' if last and (i < 2 or wide > 1) else ink_])


def trail(p):
    """The near cow's walk on the ground: (columns gone since pose 0, gait, pose of her gait). She stops at pose 8, scrapes and feeds for eight poses and trots two strides to catch up."""
    p = p % BEATS
    if p < 8:
        return 2 * p, 'walk', p
    if p < 16:
        return 16, 'stand', p - 8
    if p < 24:
        return 16 + 4 * (p - 16), 'trot', p - 16
    return 48 + 2 * (p - 24), 'walk', p - 24


def held(p, late=0):
    """Her place on the panel against the rest of the line, which walks on: 0 in step with it, negative when she has fallen behind."""
    q = (p - late) % BEATS
    gone, gait, r = trail(q)
    return gone - 2 * q, gait, r


SCRAPE = {1: (4, 2), 2: (-1, 0), 3: (4, 2), 4: (-1, 0)}         # the near fore hoof while she scrapes: lifted forward, drawn back
CHIPS = {2: ((6, 2), (4, 1), (5, 4)), 3: ((3, 1), (1, 2)), 4: ((6, 3), (4, 1), (5, 2)), 5: ((3, 1), (1, 3))}   # snow flung back under her: columns from her tail, rows above her hooves


def cow(p):
    dx, gait, r = held(p)
    feet = hooves(gait, r)
    top = 'walk'
    if gait == 'stand':
        feet[1] = SCRAPE.get(r, (0, 0))
        top = 'walk' if r == 0 else 'mid' if r in (1, 2, 3, 7) else 'graze'
    return dx, top, feet, int(gait == 'trot' and r % 2 == 1)


def calf(p):
    dx, gait, r = held(p, 2)
    return dx, 'mid' if gait == 'stand' and 2 <= r < 6 else 'walk', hooves(gait, r), int(gait == 'trot' and r % 2 == 1)


def lay_animal(T, rows, x, foot, ink, hips, long, feet, up=0, way=1, wide=2, reach=(1.15, 0.34), shade=4.0):
    """One reindeer with its low-sun shadow, which starts at its hooves and lies away from the sun, up the slope behind it to the right."""
    A = Tones()
    w = max(len(r) for r in rows)
    base = foot if rows[-1].strip('.') == '' else foot - long + 1 - up
    if 1 < long < 4:                                           # far off the legs are thin: the far pair pale, so that they do not close to a block
        ink = dict(ink, L=(HIDE, 4.4), l=(HIDE, 1.6), o=(HIDE, 1.6))
    if hips:
        legs(A, x, foot, hips, long, feet, ink, way, w, wide)
    A.sprite(rows, x, base, ink, flip=way < 0)
    on = A.step >= 0
    dark = np.zeros((N, N), bool)
    for y, c in zip(*np.nonzero(on)):
        h = foot - y
        sy = int(round(foot - reach[1] * h))
        for e in (0, 1):
            sx = int(round(c + reach[0] * h + e * 0.6))
            if 0 <= sx < N and 0 <= sy < N:
                dark[sy, sx] = True
    dark &= T.isa(SNOW)
    T.step[dark] = np.where(T.step[dark] > shade + 1, shade, np.minimum(T.step[dark], np.maximum(2.0, T.step[dark] - 1.0)))
    for n in A.names:
        m = A.name == A.index(n)
        T.put(m, n, A.step)


# small and far ahead, going away to the right in a teal hill jacket and navy trousers, a full pale feed sack (s, S its shade) over the far shoulder, its lower end behind the back, one arm raised to hold
# its neck: h hair, f face and hand, j jacket, J its shade, t trousers
HERDER_TOP = ['...hh.',
              '..shf.',
              '.sfjjj',
              'ssSjJ.',
              'ssSjJ.']
HERDER = [HERDER_TOP + ['.S.tt.', '..t.t.'], HERDER_TOP + ['.S.tt.', '...tt.']]
HERDER_INK = dict(s=(HIDE, 9.6), S=(HIDE, 7.4), h=('uk_hair', 1.6), f=('uk_skin', 5.0), j=('uk_cloth_teal', 3.6), J=('uk_cloth_teal', 2.4), t=('uk_cloth_navy', 1.6))


def herd(T, P, p):
    """Everyone, farthest first."""
    x, foot = P['herder']
    T.sprite(HERDER[p // 2 % 2], x, foot, HERDER_INK)
    for rows, x, foot, way, ink, hips, long, late in P['line']:
        if hips is None:
            lay_animal(T, rows[(p + late) // 2 % 2], x, foot, ink, None, 1, None, way=way, reach=(0.8, 0.3), shade=5.25)
        else:
            lay_animal(T, rows, x, foot, ink, hips, long, hooves('walk', p + late), way=way, wide=1 if long < 4 else 2, reach=(0.8, 0.3) if long < 4 else (1.15, 0.34), shade=5.25 if long < 4 else 4.0)
    x, foot = P['cow']
    dx, top, feet, up = cow(p)
    lay_animal(T, COW[top], x + dx, foot, coat(0.0), (2, 8), 5, feet, up)
    if held(p)[1] == 'stand':
        for c, h in CHIPS.get(held(p)[2], ()):
            T.dot(x + dx + c, foot - h, SNOW, 9.5)
    x, foot = P['calf']
    dx, top, feet, up = calf(p)
    lay_animal(T, CALF[top], x + dx, foot, coat(1.4, 8.8), (2, 6), 4, feet, up)


# ---- the ground that goes by: 2 columns a pose, 64 a loop

def path(pts, n=400):
    """A smooth line through (x, row) points in order, as arrays (Catmull-Rom)."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for i in range(1, len(p) - 2):
        t = np.linspace(0, 1, n // (len(p) - 3), endpoint=False)[:, None]
        a, b, c, d = p[i - 1], p[i], p[i + 1], p[i + 2]
        out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.concatenate(out).T


def furrow(T, P, p):
    """The lines the herd has trodden: a shallow trough in the snow with darker prints in it that go by with the ground, 2 columns a pose near us and about 1 under the farther animals."""
    for pts, near in ((P['far_trod'], False), (P['trod'], True)):
        seen = np.zeros((N, N), bool)
        for x, y in zip(*path(pts)):
            for dy in (0, 1) if near else (0,):
                c, r = int(np.floor(x)), int(round(y)) + dy
                if 0 <= c < N and 0 <= r < N and not seen[r, c]:
                    seen[r, c] = True
                    if near:
                        T.step[r, c] = max(1.5, T.step[r, c] - (1.25 if dy == 0 else 0.75) - 0.75 * (_hash((c + 2 * p) % N // 2, dy, 77) > 0.55))
                    else:
                        T.step[r, c] = max(2.0, T.step[r, c] - 0.5 - 1.75 * (_hash(int(slow(c) + p) % BEATS // 2, 0, 78) > 0.5))


def slow(c):
    """Poses the farther ground takes to go by from column 0 to column c: it passes at 1.3 columns a pose on the left, where the line is nearer, and 0.7 on the right, and comes round once a loop."""
    return np.log(1.3 / (1.3 - 0.6 * c / N)) * N / 0.6


# heather and stones where the wind has cleared the snow: s sprig, S its lit tip, q the dark of the plant, f frosted tip, g granite, G its lit top, w snow lying on it
THINGS = {
    'patch': ['...S.....f..',
              '.sSs.S..ssS.',
              'sqsqssqsqssf',
              '.qsqqsqqsqq.'],

    'tuft': ['S.f',
             'qs.'],
    'stone': ['.www.',
              'gGGgg',
              'qgggq'],
}
THING_INK = dict(s=(HEATH, 3.4), S=(HEATH, 6.6), q=(HEATH, 1.8), f=(SNOW, 8.6), g=(ROCK, 2.8), G=(ROCK, 5.0), w=(SNOW, 8.4))


def things(T, P, p):
    for kind, x, foot in P['things']:
        rows = THINGS[kind]
        c = (x - 2 * p + 16) % N - 16
        for q in (c, c + N):
            T.sprite(rows, q, foot, THING_INK)


# her breath, pose by pose: how thick it is (tenths), from the muzzle at the lower left, rising, spreading and thinning
WISP = [['.5.',
         '85.'],
        ['..4.',
         '.65.',
         '75..'],
        ['..34.',
         '.553.',
         '.64..',
         '4....']]
BREATHS = ((9, 11, 18, 5), (12, 14, 17, 2))                 # first and last pose, and where: columns from her tail, rows above her hooves


def breath(im, x, y, age):
    """A wisp of breath `age` poses old, its foot at (x, y) just ahead of the muzzle."""
    a = np.zeros((N, N, 1))
    rows = WISP[age]
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c != '.' and 0 <= x + i < N:
                a[y - len(rows) + 1 + j, x + i] = int(c) / 10
    im[:] = im * (1 - a) + colours(HIDE, np.array(9.9)) * a


def veil(im, P, p, strength=1.0):
    """Once a loop a thin veil of blown snow slides over the shoulder's crest from the left, its streaks moving with it."""
    v = P['veil']
    head = -34 + 4.0 * (p - v['start'])
    u = (XX - head) / 34.0
    top = curve_smooth(P['swells'][0]['line'], XX)
    d = YY - np.round(top)
    thick = np.sin(np.pi * np.clip(u, 0, 1)) ** 1.3 * np.clip(1 - np.abs(d + 1.2 + 1.6 * np.sin(XX / 9.0)) / v['half'], 0, 1)
    a = whole(1.05 * thick * np.clip(0.35 + 1.7 * (vn((XX - 4.0 * p) / 8.0, YY + 0.25 * XX, 1.0, 71) - 0.2), 0.15, 1), 6)
    a = np.clip(a, 0, 0.8)[..., None] * strength
    im[:] = im * (1 - a) + colours(SNOW, np.array(8.8)) * a


GREY, DARK, FAWN = coat(0.4, 8.6), coat(-1.0, 8.0), coat(0.6, 9.2)
WHITE = dict(coat(3.2, 9.6), a=(HIDE, 2.6), A=(HIDE, 4.2), k=(HIDE, 1.0), m=(HIDE, 4.6))
# the line up the slope, farthest first, all going to the right: sprite, column, row of the hooves, way, coat, hips, leg rows, how late in its step; the last is the big dark male near us, who has shed his antlers
MALE = coat(-1.6, 6.8, 1.0)
PLAN[True].update(
    herder=(57, 31), cow=(21, 60), calf=(9, 61), near=49,
    line=[(FAR6, 46, 33, 1, FAWN, None, 0, 1), (FAR7, 36, 36, 1, DARK, None, 0, 3), (FAR8, 23, 39, 1, GREY, (2, 5), 3, 2), (PALE, 4, 42, 1, WHITE, (2, 5), 3, 1), (BULL, 42, 57, 1, MALE, (2, 7), 4, 2)],
    trod=[(-3, 62), (9, 61), (23, 60), (38, 59), (50, 57), (60, 54), (68, 51)], far_trod=[(-3, 43), (7, 42), (17, 41), (28, 39), (39, 36), (50, 33), (60, 31)],
    things=[('patch', 50, 61), ('stone', 5, 63), ('tuft', 34, 63)],
    veil=dict(start=9, half=5.0))
PLAN[False].update(
    herder=(57, 38), cow=(21, 62), calf=(9, 63), near=53,
    line=[(FAR6, 46, 39, 1, FAWN, None, 0, 1), (FAR7, 36, 41, 1, DARK, None, 0, 3), (FAR8, 24, 43, 1, WHITE, (2, 5), 3, 2), (BULL, 42, 61, 1, MALE, (2, 7), 4, 2)],
    trod=[(-3, 63), (9, 62.5), (23, 62), (38, 62), (50, 61), (60, 58), (68, 55)], far_trod=[(-3, 48), (10, 47), (24, 43.25), (30, 42), (35, 41), (40, 40.5), (50, 39), (60, 38)],
    things=[('patch', 50, 63), ('tuft', 34, 63)],
    veil=dict(start=9, half=4.0))


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = land(art)
    furrow(T, P, p)
    things(T, P, p)
    ground = T.copy()
    herd(T, P, p)
    ground.lay(im)
    x, foot = P['cow']
    veil(im, P, p)
    over = np.zeros((N, N, 3))
    T.lay(over)
    veil(over, P, p, 0.5)
    on = (T.step != ground.step) | (T.name != ground.name)
    body = on & ~T.isa(SNOW)
    shade = on & T.isa(SNOW)
    im[shade] = over[shade]
    for start, last, dx, dy in BREATHS:                         # her breath while she stands: it hangs at the muzzle that made it, and is gone before she moves on
        if start <= p <= last:
            breath(im, x + held(p)[0] + dx, foot - dy, p - start)
    im[body] = over[body]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'herd')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade(SKY, i / 10))) for t in TEXT for i in range(36, 101)) >= 4.55
    skies = {'cairngorm dawn': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
