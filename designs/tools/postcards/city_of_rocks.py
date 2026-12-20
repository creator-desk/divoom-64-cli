"""city-of-rocks: climbers on tall granite spires in a sagebrush valley at golden hour, ropes like threads, a tent, a nuthatch; Idaho, held for 2028, on a 64x64 LED panel.

The picture. A September evening at City of Rocks in the south of Idaho, the sun low in the west on our left. Out of a valley of sagebrush and gold rabbitbrush rises one granite tower, rounded and jointed:
a broad foot of boulders, a lower flake leaning on its left side, a tall body split by one long crack and finer joints, narrowing to a rounded summit with a lower shoulder on its east side. The sun has
left the valley floor: the sage, the tent and the tower's foot lie in the evening shade, while the tower's upper west faces still glow gold and its east faces lie in blue-violet shade. Farther off, in the warm haze, more domes and towers stand up from the low hills. A climber in a white helmet works up
the face beside the crack on a top rope; the rope runs as one teal thread from the anchor on the cap down past the climber to the belayer, who stands on the boulders at the tower's foot looking up. On the
flat in front of the tower an orange ridge tent is pitched in the sage. Near us on the right a weathered silver limb of the juniper beside us reaches in against the sky, and a white-breasted nuthatch is working along it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the climber mid-route, reaching. They climb on, a hold at a time, the belayer taking in rope, to the anchor under the cap;
a pause there; then the belayer lowers them down the face, feet on the rock, back to where the loop began, and they reach for the next hold. The nuthatch hops along its limb, probes the bark and hops back.

The face. The tower stands at the right, its summit clear of the clock and the date, the route low on it, below row 28; the limb and the nuthatch in the left-hand column; the tent and a juniper
between. Nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). We stand on a rise above the valley floor; a point on the floor at d px a metre lies (eye height) x d rows below the horizon. Art: horizon row 43, eye 3.4 m. The tower 45 m out
at 3.5 px a metre, its foot 12 rows down (row 55), 49 rows to the summit (14 m, one of the reserve's smaller towers, near enough for its climbers to read); the leader and the belayer 6 rows from helmet to
feet; the tent 4.4 px a metre, its foot 15 rows down, 5 rows high (1.1 m) and 13 px across seen three-quarter on; the juniper by the flake 2.4 px a metre, 10 rows (4 m). The limb is about 2.5 m from us at
55 px a metre, a little above our heads: 3 px thick (6 cm), the nuthatch 8 px long (14 cm). The far towers stand 500 m and more out at about 0.3 px a metre, 15-17 rows (50-60 m). Face: horizon row 46, seen
from a little higher up the rise (eye 4.3 m): the tower 2.8 px a metre, foot 12 rows down, 41 rows (14.6 m); people 5 rows; the tent 3 px a metre, 9 px across and 4 rows high; the nuthatch 7 px.

Copied from the opener (sawtooth_stanley_dawn.py on idaho-a): the text pair TEXT, the ramps id_golden, id_sage, id_rabbitbrush, id_grass, id_lodgepole, id_log, id_steel, id_white, id_orange, id_teal,
id_yellow, id_plum, id_denim, id_skin, id_fur, id_wool; Tones, poly, uncross, curve, vn, ease, colours, whole, beat. Its own ramps, id_cityrocks_*: the granite in the low sun, the far towers in haze,
the far hills.

Helpers here: `tower` (rounded granite lobes, each lit by its own normal, with joints and a crack), `towers_far`, `hills`, `valley` (sage flats, rabbitbrush, the tower's shadow), `dusk_line` (the evening shade on the valley floor), `juniper`, `tent`,
`limb`, `climbers` (the leader, the belayer and the rope between them, as sprites and one 1 px thread), `nuthatch`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'city-of-rocks'
FRAMES, SPEED = 48, 200
META = {"title": "City of Rocks", "category": "nature",
        "description": "Climbers work up a rounded granite tower at City of Rocks, Idaho, in the golden evening light, the rope a thin thread, a tent pitched in the sagebrush below and a nuthatch on a juniper limb. "
                       "#idaho #climbing #pixelart"}
# the series' dark pair, for pale skies (from the opener)
TEXT = ('#0A1E4C', '#4E1248')

pk.register_ramps({
    # copied from the opener
    # golden hour: blue (0-1), periwinkle (2-3), rose (4-5), apricot (6-7), gold (8-9), pale gold (10)
    'id_golden': pk.make_ramp(['#3E5CB0', '#7C88C8', '#C89AB8', '#FFB884', '#FFD27A', '#FFF0C0']),
    # sagebrush: slate (0-1), grey green (2-3), sage (4-5), silver sage (6-7), pale (8-9), silver (10)
    'id_sage': pk.make_ramp(['#2A3440', '#4A5C5A', '#768A78', '#A2B096', '#CED6BC', '#F2F4E4']),
    # rabbitbrush in flower: umber (0-1), olive gold (2-3), ochre (4-5), gold (6-7), butter (8-9), pale (10)
    'id_rabbitbrush': pk.make_ramp(['#3E3A2A', '#7A6A2A', '#BE9A26', '#EEC232', '#FFE070', '#FFF6C8']),
    # dry meadow grass and straw: teal shade (0-1), olive (2-3), khaki (4-5), straw (6-7), pale straw (8-9), pale (10)
    'id_grass': pk.make_ramp(['#283A34', '#4E6440', '#8A9050', '#C4B464', '#E8D898', '#FFF6D4']),
    # lodgepole and fir (here juniper): ink (0-1), blue green (2-3), pine (4-5), green (6-7), pale needles (8-9), sunlit (10)
    'id_lodgepole': pk.make_ramp(['#081626', '#102C3A', '#1C4646', '#366656', '#76987A', '#C4D8A6']),
    # logs, weathered wood: ink (0-1), dark brown (2-3), brown (4-5), honey (6-7), pale wood (8-9), sunlit (10)
    'id_log': pk.make_ramp(['#1C1424', '#3E2C34', '#6A4A40', '#9A7054', '#C8A07C', '#F0D6B4']),
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    'id_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    'id_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    'id_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'id_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'id_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    'id_wool': pk.make_ramp(['#2C2C48', '#545470', '#86849A', '#B4B0BC', '#DEDAD8', '#FFFCF4']),
    # ---- City of Rocks' own
    # granite in the low sun: ink violet (0-1), slate violet (2-3), blue grey (4-5), warm grey (6), tan gold (7-8), pale gold (9-10); grey-blue in the cracks, never pink
    'id_cityrocks_granite': pk.make_ramp(['#1C1A38', '#373A60', '#5E6284', '#8E8A8E', '#C9A577', '#F6DCA2']),
    # the far towers in the evening haze: lilac (0-3), rose grey (4-6), warm haze (7-8), lit gold haze (9-10)
    'id_cityrocks_far': pk.make_ramp(['#4A5490', '#6A70A6', '#8E8CB4', '#B49EB0', '#D8B4A6', '#F2D2A6']),
    # the far hills of sage and grass in haze: violet (0-2), grey violet (3-4), sage haze (5-6), gold haze (7-8), pale (9-10)
    'id_cityrocks_hills': pk.make_ramp(['#3E4270', '#5C6488', '#7E8892', '#A69E8C', '#CCB48C', '#EED6A8']),
})
FINE = ('id_golden', 'id_cityrocks_far', 'id_cityrocks_hills')      # ramps laid in quarter steps; the others in half steps
SAFE = {'id_golden': 2.7}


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


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour (from the opener). A step of -1: nothing."""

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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Still parts only; `keep`: pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hit = (c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)
        if keep is not None:
            hit &= ~keep[1:-1, :-2]
        hits = list(zip(*np.where(hit)))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def seg(T, a, b, name, step, skip=None):
    """A 1 px line from a to b, (column, row), its ends included; `skip`: pixels left alone."""
    (x0, y0), (x1, y1) = a, b
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    done = []
    for t in np.linspace(0, 1, n):
        x, y = int(np.floor(x0 + (x1 - x0) * t + 0.5)), int(np.floor(y0 + (y1 - y0) * t + 0.5))
        if (x, y) in done or (skip is not None and 0 <= x < N and 0 <= y < N and skip[y, x]):
            continue
        done.append((x, y))
        T.dot(x, y, name, step)
    return done


# ---- light: the low sun in the west, on our left and a little behind us

SUN = np.array([-0.72, -0.28, 0.64])          # toward the sun: left (-x), up (-row), toward us
SUN = SUN / np.linalg.norm(SUN)


def sky(T, stops, glow):
    """The evening sky on id_golden from (row, step) stops, warmed toward the low sun beyond the left edge: glow (row, reach, lift)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    gy, reach, lift = glow
    s = s + lift * np.exp(-((XX + 8) / reach) ** 2 - ((YY - gy) / (0.7 * reach)) ** 2)
    T.put(YY < N, 'id_golden', whole(np.clip(s, 0, 10), 4))


# ---- granite

def lobe_light(on, round_top=4.0, round_side=1.0):
    """How much of the low sun each pixel of a rounded granite lobe takes (0..1): its normal from where the pixel lies across its own row's span (a rounded column) and how near it is to the lobe's top
    in its own column (a rounded crown)."""
    lit = np.zeros((N, N))
    rows = np.where(on.any(1))[0]
    top = np.where(on.any(0), np.argmax(on, 0), N)
    for y in rows:
        xs = np.where(on[y])[0]
        a, b = xs.min() - 0.5, xs.max() + 0.5
        u = np.clip((XX[y, xs] - (a + b) / 2) / max(1.0, (b - a) / 2), -1, 1) * round_side
        t = np.clip(1 - (y - top[xs]) / round_top, 0, 1) * 0.85
        nz = np.sqrt(np.clip(1 - u ** 2 - t ** 2, 0.04, 1))
        n = np.stack([u, -t, nz])
        n = n / np.linalg.norm(n, axis=0)
        lit[y, xs] = np.clip(np.tensordot(SUN, n, 1), 0, 1)
    return lit


def tower(T, lobes, cracks, joints, seed=3):
    """A granite tower from rounded lobes, painted back to front: each lobe a polygon lit by its own normal (lit faces gold, shaded faces blue-violet), large soft blocks of tone across it, a darker seam
    where a lobe stands in front of another; then joints (slanting dark lines that stop short of any crack) and cracks (hand-laid paths: a dark line with a lit lip on its left). Returns the tower's mask."""
    mask = np.zeros((N, N), bool)
    for lb in lobes:
        on = poly(lb['pts'])
        lit = lobe_light(on, lb.get('round', 4.0))
        blocks = vn(XX / 1.0 + 7 * len(lb['pts']), YY / 2.2, 2.6, seed)
        turn = ease((lit - lb.get('edge', 0.30)) / 0.42)
        step = lb.get('shade', 2.4) + lb.get('sun', 6.6) * turn + 0.5 * (blocks > 0.68) - 0.5 * (blocks < 0.25)
        # the warmest light on the faces turned most toward the sun; streaks of grey down the lit face below each lobe's crown
        streak = (vn(XX * 1.0, YY / 6.0, 1.6, seed + 4) > 0.82) & (lit > 0.5)
        step = step - 1.0 * streak
        seam = on & mask & ~np.roll(on, -1, 1)          # where this lobe's right edge lies over an earlier lobe
        T.put(on, 'id_cityrocks_granite', whole(np.clip(step, 0.8, 9.6), 2))
        T.put(seam, 'id_cityrocks_granite', 1.6)
        under = on & ~np.roll(on, 1, 0) & np.roll(mask, 1, 0)   # this lobe's top edge where it sits on an earlier one
        T.put(under, 'id_cityrocks_granite', np.where(lit > 0.4, 8.6, 4.0))
        mask |= on
    for pts in joints:
        seg(T, pts[0], pts[1], 'id_cityrocks_granite', 1.6)
    for k, pts in enumerate(cracks):                  # the first is the long crack, dark, with a lit lip; the rest are fine joints a few steps under the rock round them
        P = np.array(pts, float)
        for i in range(len(P) - 1):
            for x, y in seg(T, P[i], P[i + 1], 'id_cityrocks_granite', 1.2 if k == 0 else 4.6):
                if k == 0 and 0 <= x - 1 < N and 0 <= y < N and mask[y, x - 1] and T.step[y, x - 1] > 4.5:
                    T.dot(x - 1, y, 'id_cityrocks_granite', min(9.4, T.step[y, x - 1] + 1.0))
    return mask


def towers_far(T, shapes, seed=5):
    """The far towers and domes in the evening haze: soft rounded silhouettes (column, row) with their west sides lit gold and their east sides lilac, a few faint upright joints."""
    for pts in shapes:
        on = poly(pts) & (T.step >= 0)
        lit = lobe_light(on, 3.0)
        j = vn(XX * 1.0, YY / 4.0, 1.4, seed) > 0.8
        T.put(on, 'id_cityrocks_far', whole(2.4 + 6.0 * ease((lit - 0.3) / 0.4) - 0.8 * j, 4))


def hills(T, pts, foot, seed=7):
    """The far low hills of sage and grass in haze, lit gold along their crests, darker in the folds."""
    top = curve(pts, XX[0]) + 0.6 * (vn(XX[0], 0 * XX[0], 3.0, seed) - 0.5)
    on = (YY >= np.round(top)[None, :]) & (YY <= foot)
    fold = vn(XX / 1.0, YY * 2.0, 4.0, seed + 1)
    s = 4.6 + 2.2 * (YY <= np.round(top)[None, :] + 1) - 1.0 * (fold > 0.62) + 0.6 * (fold < 0.3)
    T.put(on, 'id_cityrocks_hills', whole(s, 4))
    return on


# ---- the valley

def valley(T, horizon, near, shadow, seed=11):
    """The valley floor from the horizon to us: dry straw grass in the evening light, and on it sagebrush as many small rounded clumps on a jittered lattice, wider than tall, growing with nearness: a
    dark foot, a grey-green body and a silver-gold top on the west side; a few gold rabbitbrush clumps by hand; then the tower's long shadow (a polygon) laid as steps taken off the ground ramps."""
    ground = YY >= horizon

    def field(dx=0.0, dy=0.0):
        d = np.maximum(YY + dy - horizon + 1.0, 0.6)
        X, Z = (XX + dx - 31.5) * 3.2 / d, 44.0 / d
        return 0.65 * vn(X + 0.35 * Z, Z * 1.7, 1.0, seed) + 0.35 * vn(X * 2.3 + 5, Z * 3.1, 1.0, seed + 1)
    n = field()
    up, down = field(-0.8, -1.0), field(0.6, 1.0)
    q = np.clip((YY - horizon) / max(1.0, N - horizon), 0, 1)               # 0 far .. 1 near
    T.put(ground, 'id_grass', whole(5.2 - 1.2 * q + 0.6 * (vn(XX * 0.4, YY * 1.5, 3.0, seed + 2) > 0.62), 2))
    sage = ground & (n > 0.47 - 0.12 * (q < 0.3))                          # far off, the sage closes into a calmer grey-green band
    T.put(sage, 'id_sage', whole(3.4 - 0.6 * q + 0.5 * (n > 0.62), 2))
    T.put(sage & (up < n - 0.05) & (q >= 0.25), 'id_sage', whole(5.4 - 0.6 * q, 2))      # the silver-gold rim on each near clump's west top
    T.put(sage & (down < 0.47) & (q > 0.3), 'id_sage', whole(2.0 - 0.4 * q, 2))         # its shaded foot
    for x, y, a in near:                                                      # rabbitbrush in flower, hand-placed
        d = ((XX - x) / a) ** 2 + ((YY - y) / (0.6 * a)) ** 2 + 0.6 * (vn(XX, YY, 1.2, seed + 3) - 0.5)
        on = (d < 1) & ground
        T.put(on, 'id_rabbitbrush', whole(np.where((XX - x) + (YY - y) * 1.5 < 0, 6.6, 4.6), 2))
        T.put(on & (YY >= y + 0.6 * a - 0.5), 'id_rabbitbrush', 2.4)
    if shadow is not None:
        sh = poly(shadow) & ground
        for name, drop in (('id_grass', 2.4), ('id_sage', 1.6), ('id_rabbitbrush', 2.4)):
            on = sh & (T.name == T.index(name))
            T.step[on] = np.maximum(0.6, T.step[on] - drop)


def juniper(T, x, foot, tall, light=0.0, seed=13):
    """A Utah juniper standing by the tower: a short twisted trunk and a crown of a few overlapping rounded tufts, blue-green, lit gold-green on the west, darker inside."""
    rng = np.random.default_rng(seed)
    w = tall * 0.8
    on = np.zeros((N, N), bool)
    lit = np.zeros((N, N))
    for k in range(9):
        cx = x + (rng.random() - 0.5) * w * 0.8
        cy = foot - tall * (0.45 + 0.4 * rng.random())
        r = tall * (0.18 + 0.1 * rng.random())
        d = ((XX - cx) / r) ** 2 + ((YY - cy) / (0.8 * r)) ** 2 + 0.5 * (vn(XX, YY, 1.0, seed + k) - 0.5)
        tuft = d < 1
        lit = np.where(tuft, np.clip(-((XX - cx) / r) * 0.7 - ((YY - cy) / r) * 0.5, 0, 1), lit)
        on |= tuft
    T.put(on, 'id_lodgepole', whole(2.0 + 3.2 * lit + light, 2))
    trunk = (np.abs(XX - (x + (YY - foot) * 0.15)) <= 0.6) & (YY <= foot) & (YY > foot - tall * 0.35)
    T.put(trunk & ~on | trunk & (YY > foot - tall * 0.3), 'id_log', 2.4 + light)
    return on | trunk


def tent(T, x, foot, art):
    """A ridge tent seen three-quarter on, its door end toward the sun: a level ridge, the sunlit front triangle with a cream open door, the long side in orange with a rust seam between front and side and a
    shaded hem, a dark foot line. Plain cloth, no marks."""
    T.sprite(TENT[art], x, foot, TENT_INK)


# A front (sunlit end, apricot), D the open door (cream inner tent), R the roof side (orange), o the seam between front and side, r the side's shaded hem, k the foot line
TENT = {True: ['....RRRRRRRR.',
               '...AoRRRRRRRR',
               '..AAAoRRRRRRR',
               '.AADAAoRRRRRR',
               'AADdDAAorrrrr',
               'kkkkkkkkkkkkk'],
        False: ['...RRRRR.',
                '..AoRRRRR',
                '.AADAorrr',
                'AADdDAorr',
                'kkkkkkkkk']}
TENT_INK = dict(A=('id_orange', 7.4), D=('id_white', 7.4), d=('id_orange', 1.6), R=('id_orange', 5.4), o=('id_orange', 3.0), r=('id_orange', 4.2), k=('id_sage', 0.6))


def near_tree(T, art):
    """The juniper beside us, the nearest thing in the picture and the darkest and sharpest: a twisted silver trunk rising from the panel's bottom edge, its grain winding round it in slanting bands,
    lit gold down its west edge and deep slate on the east; at its top a dense crown of overlapping tufts, near-black blue-green with lit west lips, standing over the far towers and the sage."""
    P = NEAR[art]
    on = poly(P['trunk'])
    left = np.where(on.any(1), np.argmax(on, 1), N)[:, None]
    right = np.where(on.any(1), N - 1 - np.argmax(on[:, ::-1], 1), -1)[:, None]
    u = (XX - left) / np.maximum(1.0, right - left)
    grain = ((XX * 0.9 + YY * 0.45) % 4.0) < 1.0                     # the twist, slanting bands
    step = np.where(u < 0.2, 6.6, np.where(u < 0.55, 3.0, 1.2)) - 1.0 * (grain & (u >= 0.2))
    T.put(on, 'id_wool', whole(np.clip(step, 0.4, 9), 2))
    T.put(on & (XX == left), 'id_log', 7.8)
    return on


def crown(T, art, seed=33):
    """The near juniper's crown, laid after its limb so it covers the limb's root."""
    for k, (cx, cy, a, b) in enumerate(NEAR[art]['crown']):
        d = ((XX - cx) / a) ** 2 + ((YY - cy) / b) ** 2 + 0.6 * (vn(XX * 1.5, YY * 1.5, 1.0, seed + k) - 0.5)
        tuft = d < 1
        u = (XX - cx) / a + 0.8 * (YY - cy) / b
        T.put(tuft, 'id_lodgepole', whole(np.where(u < -0.75, 4.6, np.where(u < 0.1, 1.6, 0.6)), 2))


NEAR = {True: dict(trunk=[(53.4, 64), (54.8, 57), (56.6, 50), (56.4, 44), (57.6, 38.4), (59.4, 35.0), (61.4, 34.6), (62.0, 38.6), (61.4, 44), (62.6, 51), (64, 56), (64, 64)],
                   crown=[(60.4, 30.0, 4.8, 3.8), (63.6, 24.6, 3.8, 4.4), (56.6, 33.4, 3.4, 2.4), (62.4, 37.0, 3.4, 2.4), (54.6, 38.2, 2.8, 1.8), (59.6, 41.6, 3.4, 2.0), (64.0, 43.4, 2.4, 2.2)]),
        False: dict(trunk=[(0, 64), (0, 37.4), (1.6, 36.0), (3.6, 37.0), (4.6, 41), (5.2, 47), (6.8, 54), (8.6, 64)],
                    crown=[(1.6, 34.2, 3.2, 2.6), (0.2, 30.8, 2.4, 2.6), (4.4, 37.8, 1.8, 1.4)])}


def limb(T, art):
    """A limb of the juniper beside us, coming in from the panel's edge: weathered silver wood, its top lit gold by the low sun, its underside in shade, tapering to a split tip; a spray of juniper foliage
    on it at the edge. Returns the limb's top row by column (where the nuthatch's feet go)."""
    P = LIMB[art]
    xs = np.arange(N)
    mid = curve(P['path'], xs)
    lo, hi = min(P['path'][0][0], P['path'][-1][0]), max(P['path'][0][0], P['path'][-1][0])
    inside = (xs >= lo) & (xs <= hi)
    far_end = P['twig'][0][0]                                              # the thin tip
    thick = np.interp(np.abs(xs - far_end), [0, 4, 30], [1.0, 2.0, 3.4])
    top = np.where(inside, np.round(mid - thick / 2).astype(int), N)
    bot = np.where(inside, np.round(mid + thick / 2).astype(int), -1)
    on = (YY >= top[None, :]) & (YY < bot[None, :])
    T.put(on, 'id_wool', 3.0)
    T.put(on & (YY == top[None, :]), 'id_log', 7.6)
    T.put(on & (YY == bot[None, :] - 1) & (bot[None, :] - top[None, :] >= 3), 'id_wool', 1.8)
    for x, y in P.get('twig', []):                                         # the split tip
        T.dot(x, y, 'id_log', 7.4)
    for cx, cy, a, b in P['spray']:
        d = ((XX - cx) / a) ** 2 + ((YY - cy) / b) ** 2 + 0.7 * (vn(XX * 1.4, YY * 1.4, 1.0, 31) - 0.5)
        sp = d < 1
        u = (XX - cx) / a + (YY - cy) / b
        T.put(sp, 'id_lodgepole', whole(np.where(u < -0.5, 5.4, np.where(u < 0.5, 3.4, 2.0)), 2))
    return top


LIMB = {True: dict(path=[(45, 31.4), (49, 32.0), (53, 33.4), (56, 35.0), (59, 37.4)], twig=[(44, 30)], spray=[]),
        False: dict(path=[(3, 40.6), (6, 39.2), (9, 38.4), (12, 38.0), (13, 38.0)], twig=[(14, 37)],
                    spray=[])}


def dusk_line(T, pts):
    """The evening shade: the sun has gone behind the hills on the left for the valley floor, so the ground, the tent and the foot of the tower lie in shade below a slanting line (column, row), soft
    over two rows, while the tower's upper faces still hold the gold."""
    line = curve(pts, XX[0])[None, :]
    dim = np.clip((YY - line) / 2.0, 0, 1)
    for name, drop in (('id_grass', 1.6), ('id_sage', 1.0), ('id_rabbitbrush', 2.0), ('id_lodgepole', 0.6), ('id_orange', 1.4), ('id_white', 1.6)):
        on = (T.name == T.index(name)) & (dim > 0)
        T.step[on] = np.maximum(0.4, T.step[on] - drop * dim[on])
    g = (T.name == T.index('id_cityrocks_granite')) & (dim > 0)
    T.step[g] = T.step[g] - dim[g] * np.maximum(0, T.step[g] - 3.4) * 0.75


# ---- the climbers: small, seen from behind on the face (the leader) and from the side at the tower's foot (the belayer)

# H helmet, h its shade, s skin (hands, neck), c top, C its shade, t trousers, T their shade, k shoes, b harness
LEADER = {
    True: {
        'reach r': ['....s',
                    '.HHc.',
                    '.cCc.',
                    'scC..',
                    '.bb..',
                    't..T.',
                    'k...k'],
        'reach l': ['s....',
                    '.cHH.',
                    '.cCc.',
                    '..cCs',
                    '..bb.',
                    '.t..T',
                    'k...k'],
        'clip': ['.s...',
                 '.cHH.',
                 '.cCc.',
                 '..cCs',
                 '..bb.',
                 '..t.T',
                 '..k.k'],
        'hang': ['.HH..',
                 '.cCs.',
                 '.cCs.',
                 '.bb..',
                 '.tT..',
                 '.k.k.'],
    },
    False: {
        'reach r': ['...s',
                    '.HHc',
                    '.cC.',
                    'sbb.',
                    't..T',
                    'k..k'],
        'reach l': ['s...',
                    'cHH.',
                    '.cC.',
                    '.bbs',
                    't..T',
                    'k..k'],
        'clip': ['s...',
                 'cHH.',
                 '.cC.',
                 '.bbs',
                 '.t.T',
                 '.k.k'],
        'hang': ['.HH.',
                 '.cCs',
                 '.bbs',
                 '.tT.',
                 '.k.k'],
    },
}
LEADER_INK = dict(H=('id_white', 7.6), h=('id_white', 4.6), s=('id_skin', 7.0), c=('id_denim', 5.0), C=('id_denim', 3.0), b=('id_steel', 1.6), t=('id_steel', 2.6), T=('id_steel', 1.6),
                  k=('id_steel', 0.8))
# the belayer, side on facing right (the tower), head tilted back to watch; hands at the rope in front of the chest
BELAYER = {
    True: {
        'take': ['.YY..',
                 '.Yz..',
                 '.ccs.',
                 '.cCs.',
                 '.tT..',
                 '.kk..'],
        'pull': ['.YY..',
                 '.Yz.s',
                 '.ccs.',
                 '.cC..',
                 '.tT..',
                 '.kk..'],
        'brake': ['.YY..',
                  '.Yz..',
                  '.cc..',
                  '.cCs.',
                  '.tTs.',
                  '.kk..'],
    },
    False: {
        'take': ['YY..',
                 'Yz..',
                 'cCs.',
                 'tT..',
                 'kk..'],
        'pull': ['YY.s',
                 'Yzs.',
                 'cC..',
                 'tT..',
                 'kk..'],
        'brake': ['YY..',
                  'Yz..',
                  'cC..',
                  'tTs.',
                  'kk..'],
    },
}
BELAYER_INK = dict(Y=('id_yellow', 6.0), z=('id_skin', 2.4), s=('id_skin', 2.0), c=('id_plum', 4.4), C=('id_plum', 2.6), t=('id_log', 3.8), T=('id_log', 2.4), k=('id_steel', 0.8))
# where the rope runs from the leader's harness (column, row) inside each sprite
TIE = {True: {'reach r': (2, 4), 'reach l': (2, 4), 'clip': (2, 4), 'hang': (3, 3)}, False: {'reach r': (1, 3), 'reach l': (2, 3), 'clip': (2, 3), 'hang': (3, 2)}}


# the story: climb from frame 0's place up to the anchor (poses 0-17), clip and rest (18-20), lowered back down (21-30), reach again (31)
UP, REST, DOWN = 18, 21, 31


def rope_x(art, y):
    """The rope's column at a row: one straight thread from the anchor to the belayer's hands."""
    R = ROUTE[art]
    (ax, ay), (hx, hy) = R['anchor'], R['hand']
    return ax + (hx - ax) * (y - ay) / (hy - ay)


def leader_at(art, p):
    """The leader's sprite pose and its left column and foot row at pose p: set so that the harness lies on the rope."""
    R = ROUTE[art]
    y0, y1 = R['low'], R['high']
    if p < UP:
        k = int(np.floor((y0 - y1) * p / UP + 1e-9))
        pose = 'reach r' if k % 2 == 0 else 'reach l'
        y = y0 - k
    elif p < REST:
        pose, y = 'clip', y1
    elif p < DOWN:
        t = (p - REST + 1) / (DOWN - REST + 1)
        y = int(round(y1 + (y0 - y1) * t))
        pose = 'hang'
    else:
        pose, y = 'reach l', y0
    rows = LEADER[art][pose]
    tx, ty = TIE[art][pose]
    tie_y = y - len(rows) + 1 + ty
    x = int(np.floor(rope_x(art, tie_y) + 0.5)) - tx
    return pose, x, y


def belayer_at(p):
    if p < UP:
        return 'take' if (p // 2) % 2 == 0 else 'pull'
    if p < REST:
        return 'take'
    if p < DOWN:
        return 'brake'
    return 'take'


ROUTE = {True: dict(low=36, high=22, anchor=(25, 13), hand=(20, 49), belayer=(17, 52)),
         False: dict(low=49, high=38, anchor=(52, 31), hand=(47, 55), belayer=(45, 57))}


def climbers(T, art, p):
    """The rope first, one 1 px thread from the anchor's bolt down past the leader's harness to the belayer's hands, then the two people over it."""
    R = ROUTE[art]
    pose, x, foot = leader_at(art, p)
    ax, ay = R['anchor']
    seg(T, (ax, ay + 1), R['hand'], 'id_teal', 3.6)
    T.dot(ax, ay, 'id_steel', 7.0)                                # the anchor's bolt hanger, steel catching the sun
    T.sprite(LEADER[art][pose], x, foot, LEADER_INK)
    bx, bfoot = R['belayer']
    T.sprite(BELAYER[art][belayer_at(p)], bx, bfoot, BELAYER_INK)


# ---- the nuthatch: a white-breasted nuthatch side on, facing left along the limb; blue-grey back, black cap, white face and breast, a short tail cocked up, a long fine bill

NUTHATCH = {
    True: {'stand': ['..KKG...',
                     'bKWGGGG.',
                     '..WWGGGg',
                     '...WrG..',
                     '....f...'],
           'probe': ['...KKG..',
                     '..KWGGGg',
                     '.bWWGGg.',
                     'b..Wr...',
                     '....f...']},
    False: {'stand': ['.KKK...',
                      'bKWGGG.',
                      '.WWGGGg',
                      '..WrG..',
                      '...f...'],
            'probe': ['..KKK..',
                      '.KWGGGg',
                      'bWWGGg.',
                      '..Wr...',
                      '...f...']},
}
NUT_INK = dict(K=('id_steel', 1.0), G=('id_steel', 5.4), g=('id_steel', 3.2), W=('id_white', 7.2), r=('id_fur', 5.0), b=('id_steel', 1.6), f=('id_steel', 1.6))
# the hops along the limb by pose: (columns along from its place, pose)
HOPS = [(0, 'stand')] * 5 + [(0, 'probe')] * 3 + [(-2, 'stand')] * 5 + [(-2, 'probe')] * 4 + [(-4, 'stand')] * 5 + [(-2, 'stand')] * 5 + [(0, 'stand')] * 5
NUT_AT = {True: 47, False: 7}


def nuthatch(T, art, p, top):
    dx, pose = HOPS[p % len(HOPS)]
    x = NUT_AT[art] + dx
    rows = NUTHATCH[art][pose]
    w = len(rows[0])
    foot = int(min(top[max(0, min(N - 1, c))] for c in range(x, x + w) if c < N)) - 1      # the feet on the limb's top row
    T.sprite(rows, x, foot, NUT_INK)


# ---- the picture

PLAN = {
    True: dict(sky=[(0, 1.6), (10, 2.3), (22, 3.2), (32, 4.2), (40, 5.4), (44, 6.0)], glow=(40, 26.0, 1.4), horizon=43,
               hills=[(-2, 38.6), (10, 40), (22, 40.6), (40, 40.2), (52, 39.0), (66, 40)],
               far=[[(-1, 44), (-1, 30), (0.8, 27.6), (2.6, 26.8), (3.8, 28.6), (5.0, 31.0), (6.6, 31.8), (8.0, 34.4), (9.4, 44)],
                    [(48, 44), (49.4, 36), (50.6, 31.6), (51.8, 29.0), (53.0, 28.4), (54.0, 30.0), (55.0, 29.4), (56.2, 31.2), (57.2, 35.6), (59.4, 37.4), (61.4, 39.6), (62.4, 44)]],
               lobes=[dict(pts=[(36, 55), (38.4, 49.6), (42.6, 47.6), (47.4, 48.4), (50.6, 51.6), (52, 55)], round=3.0),            # boulders at the right foot
                      dict(pts=[(8, 55), (9.6, 47), (12.2, 39), (14.6, 31), (16.4, 23), (17.8, 16.6), (19.4, 11.6), (21.6, 8.2), (24.4, 6.4), (27.2, 6.2), (29.6, 7.4),
                                (31.2, 9.8), (32.0, 12.8), (34.0, 14.0), (36.2, 14.6), (38.0, 16.6), (39.0, 20), (40.2, 26), (42.0, 33), (44.4, 41), (46.6, 48), (48.4, 55)],
                           round=3.4, sun=6.8, edge=0.26),                                                                       # the tower, its summit dome and a lower shoulder
                      dict(pts=[(3.6, 55), (4.6, 46), (6.2, 39.4), (8.2, 35.6), (10.4, 34.6), (12.4, 36.4), (13.8, 41), (14.8, 55)], round=3.0, sun=6.8, edge=0.26),   # the flake on the left
                      dict(pts=[(1, 56), (2.4, 52.4), (6, 51.2), (10, 52.0), (12.4, 56)], round=2.0),                            # a boulder at the left foot
                      dict(pts=[(14.6, 56), (16.0, 53.4), (19.6, 52.4), (23.4, 53.0), (25.4, 56)], round=2.0)],                 # the boulder the belayer stands on
               cracks=[[(27, 9), (27.4, 14), (26.8, 20), (27.6, 26), (28.4, 32), (29.0, 38), (30.4, 45), (31.4, 51)], [(32.4, 13.4), (33.6, 18), (34.6, 24)],
                       [(16.4, 29), (15.8, 34), (15.2, 39)], [(20.6, 13), (20.0, 18)], [(9.4, 41), (9.0, 47)], [(18.6, 44), (18.2, 50)]],
               joints=[((38.4, 28.6), (35.6, 30.6)), ((41.2, 38.0), (37.6, 40.6))],
               shadow=[(44, 53), (64, 48.4), (64, 57.4), (46, 57.4)],
               rabbit=[(8, 60, 3.0), (31, 59, 2.4), (40, 61.6, 2.0), (3, 47, 1.4), (60, 56, 1.6)],
               juniper=(2, 51, 10), tent=(26, 58), dusk=[(-2, 45.0), (20, 46.0), (40, 45.6), (66, 43.6)]),
    False: dict(sky=[(0, 2.75), (4, 2.75), (25, 2.9), (36, 3.6), (46, 4.8)], glow=(44, 22.0, 0.9), horizon=46,
                hills=[(-2, 42.4), (12, 43.6), (26, 43.8), (38, 42.8), (50, 43.4), (66, 42.6)],
                far=[[(12, 47), (13, 40.6), (14.2, 38.0), (15.4, 37.2), (16.6, 38.6), (17.6, 37.6), (18.8, 39.0), (19.8, 42.0), (21.6, 43.4), (23, 47)],
                     [(26, 47), (27.4, 43.4), (29.0, 42.0), (30.8, 42.4), (32.0, 44.6), (33, 47)]],
                lobes=[dict(pts=[(56, 58), (57.6, 53.4), (60.6, 52.2), (64, 52.6), (64, 58)], round=2.6),
                       dict(pts=[(36, 58), (37.4, 52), (39.6, 46), (42.0, 40), (44.2, 34), (45.8, 28), (47.0, 24), (48.6, 20.6), (50.8, 18.2), (53.4, 17.2), (56.0, 17.6),
                                 (58.0, 19.4), (59.0, 22.0), (60.8, 23.2), (62.6, 24.4), (64, 26), (64, 58)], round=3.0, sun=6.8, edge=0.26),
                       dict(pts=[(31.4, 58), (32.2, 51), (33.8, 46.6), (35.8, 44.6), (37.8, 45.0), (39.0, 47.6), (39.8, 52), (40.4, 58)], round=2.6, sun=6.8, edge=0.26),
                       dict(pts=[(42.6, 59), (44, 57.0), (47.2, 56.2), (50.4, 56.8), (52, 59)], round=2.0)],
                cracks=[[(55, 20), (55.4, 24), (54.8, 29), (55.6, 34), (56.4, 40), (57.2, 46), (58.2, 52)], [(42.6, 41), (41.8, 47)], [(36.0, 48), (35.6, 53)]],
                joints=[((61.6, 33.0), (59.2, 34.8)), ((62.6, 43.0), (60.0, 45.0))],
                shadow=[(60, 57), (64, 55.6), (64, 60), (61, 60)],
                rabbit=[(10, 61, 2.6), (30, 61.6, 2.2), (22, 50, 1.4), (58, 61.4, 2.0)],
                juniper=(27, 55, 9), tent=(12, 59), dusk=[(-2, 44.0), (30, 44.6), (50, 45.4), (66, 46.0)]),
}


STILL = {}


def still(art):
    """The still picture: sky, far hills and towers, the valley, the tower, the juniper, the tent, the evening shade, the limb; with the tower's mask and the limb's top row."""
    if art in STILL:
        return STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['glow'])
    hills(T, P['hills'], P['horizon'] - 1)
    towers_far(T, P['far'])
    valley(T, P['horizon'], P['rabbit'], P['shadow'])
    jx, jfoot, jt = P['juniper']
    juniper(T, jx, jfoot, jt)
    mask = tower(T, P['lobes'], P['cracks'], P['joints'])
    tent(T, P['tent'][0], P['tent'][1], art)
    dusk_line(T, P['dusk'])
    near_tree(T, art)
    top = limb(T, art)
    crown(T, art)
    uncross(T)
    STILL[art] = (T, mask, top)
    return STILL[art]


def scene(art, p=0):
    T0, mask, top = still(art)
    T = T0.copy()
    climbers(T, art, p)
    nuthatch(T, art, p, top)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'climb')


if __name__ == '__main__':
    # the sky behind the face's text: id_golden step 2.7 or more is safe behind the dark pair
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, v in SAFE.items() for i in range(round(v * 10), 101)) >= 4.55
    skies = {'city of rocks evening': [(y, pk.shade('id_golden', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
