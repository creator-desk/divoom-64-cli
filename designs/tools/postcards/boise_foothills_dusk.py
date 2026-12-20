"""boise-foothills-dusk: walkers on a foothill trail look down on Boise's lights and its ribbon of gold trees by the river, a small dog leading; for the Idaho series on a 64x64 LED panel.

The picture. A clear September dusk in the Boise Foothills, looking south-west over the Treasure Valley. The sun has just set behind the far end of the valley: the sky is deep blue overhead and warms
through violet and rose to a peach band low in the west, where the long low line of the Owyhee Mountains lies blue across the horizon. On the left a bare foothill spur of dry grass and sagebrush runs out
toward us, its crest skylined against the afterglow and rimmed by it, and a dusty trail follows the crest and then winds down the spur's face toward the valley. Two walkers in plain modern hiking clothes have stopped on the crest
to look down: one in an orange shell with a charcoal knit cap and a day pack, one in a teal fleece and a mustard cap. A small tan dog stands ahead of them on the trail where it starts down. Below
them the valley floor spreads to the far mountains, dark blue, scattered with the city's lights: warm and white points, thickest by the river and thinning toward the edges and the far side, under a
faint warm haze. Through the middle of the lights the river's cottonwoods, gone gold, wind across the valley as a soft band, a few glints of the sky on the water inside it. No building, sign or
letter is drawn: the city is only its lights.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Quiet first: a few of the lights twinkle, slowly. The dog trots on along the crest, stops to sniff at the trail's
edge, looks back over its shoulder, and trots back to the walkers; meanwhile the walker in orange points down at the river and the one in teal turns to look. The dog turns to lead again; then quiet.

The face. The same view from a little lower: the spur's crest lies at about row 40 and the walkers' heads at row 34 and below; the sky behind the clock and the date is the dusk's upper blue, dark enough for the series'
light pair, and nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). Everything on the trail shares one scale: 6.5 px a metre in the art, 5.3 on the face, seen from about 35 m back along the crest. The walkers are 11 and 10 px
(1.7 m and 1.55 m) in the art, 9 and 8 px on the face; the dog is about 0.45 m at the shoulder and 0.7 m long, 3 rows and 5 px in the art (with its raised head and tail 5 rows and
7 px), 2 rows and 4 px on the face (4 rows and 6 px); the trail about 2 m wide, foreshortened to two rows. The valley floor lies about 250 m below, 3 to 30 km away, so the city's lights are single points, the river's band of
trees (about 150 m wide) 3 px wide at its nearest and 1 px at its farthest, and the Owyhees (some 2000 m high at about 60 km) 3 to 5 rows.

Helpers from the opener (sawtooth_stanley_dawn.py on idaho-a): beat, _hash, vn, ease, colours, whole, curve, Tones, poly, uncross, inks, sky, the series' ramps. Its own: the afterglow, the far range,
the valley floor and its haze, the river's band of trees, the lights, the spur with its trail and sage, the walkers and the dog."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'boise-foothills-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Above Boise", "category": "nature",
        "description": "Two walkers stop on a foothill trail above Boise, Idaho, at dusk to look down on the city's lights and the ribbon of gold cottonwoods along the river, their small dog leading "
                       "the way. #idaho #hiking #pixelart"}
# the series' light pair, for dusk and night: a clock in frost cream and a date in aspen gold (from the opener)
TEXT_LIGHT = ('#FFF8EC', '#FFD266')
# the highest step of each ramp that may lie behind TEXT_LIGHT (4.55:1 or more); checked in __main__
SAFE_LIGHT = {'id_dusk': 4.8}

# The opener's ramps this design uses, and its own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # dusk to blue hour: ink blue (0-1), indigo (2-3), violet (4-5), mauve (6-7), rose (8-9), peach (10)
    'id_dusk': pk.make_ramp(['#0E1446', '#2A2A78', '#5C3C92', '#A0589A', '#E88A92', '#FFC8A8']),
    # sagebrush: slate (0-1), grey green (2-3), sage (4-5), silver sage (6-7), pale (8-9), silver (10)
    'id_sage': pk.make_ramp(['#2A3440', '#4A5C5A', '#768A78', '#A2B096', '#CED6BC', '#F2F4E4']),
    # lamplight: ink (0-1), plum (2-3), ember (4-5), amber (6-7), gold (8-9), cream (10)
    'id_lamp': pk.make_ramp(['#1A1E58', '#5A2A66', '#B84E50', '#FF963E', '#FFD06C', '#FFF8D8']),
    # hair, bark, dark animals; here the dog's coat: ink (0-1), dark brown (2-3), chestnut (4-5), russet (6-7), tan (8-9), pale (10)
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # steel, black paint; here dark trousers, boots and a pack: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # denim: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # aqua cloth: navy teal (0-1), teal (2-3), aqua (4-5), pale aqua (6-7), mint (8-9), shine (10)
    'id_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    # yellow cloth: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), pale (8-9), cream (10)
    'id_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    # orange cloth: plum (0-1), brick (2-3), orange (4-5), tangerine (6-7), apricot (8-9), cream (10)
    'id_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # ---- Boise's own
    # the Owyhees at dusk: blue-violet haze, dark to the rim: ink (0-1), slate blue (2-3), violet (4-5), dusky lilac (6-7), mauve (8-9), rose grey (10)
    'id_boise_range': pk.make_ramp(['#141A44', '#262C5C', '#3A3E72', '#584E86', '#7C6494', '#A882A4']),
    # the valley floor after sunset: ink (0-1), night blue (2-3), blue violet (4-5), slate mauve (6-7), warm mauve (8-9), haze (10)
    'id_boise_valley': pk.make_ramp(['#080A20', '#141634', '#24244A', '#3C345A', '#64506A', '#9A7A80']),
    # cottonwoods gone gold, at dusk: violet shade (0-1), umber (2-3), bronze (4-5), dusky gold (6-7), gold (8-9), pale gold (10)
    'id_boise_cottonwood': pk.make_ramp(['#141430', '#2E2438', '#5A4234', '#946A30', '#C8982E', '#F0C860']),
    # dry foothill grass after sunset: ink (0-1), violet brown (2-3), dusk mauve (4-5), rose tan (6-7), lit tan (8-9), straw (10)
    'id_boise_hill': pk.make_ramp(['#0E0E22', '#221E36', '#3C3046', '#5E4652', '#8E6A64', '#C6A080']),
    # cool white street light: ink (0-1), blue (2-3), steel blue (4-5), pale blue (6-7), ice (8-9), white (10)
    'id_boise_cool': pk.make_ramp(['#141838', '#2A3260', '#4A5A8E', '#7C90C0', '#B8C8E6', '#F0F4FF']),
})
FINE = ('id_dusk', 'id_boise_valley', 'id_boise_hill', 'id_boise_cottonwood', 'id_boise_range')      # ramps laid in quarter steps; the others in half steps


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def copy(self):
        U = Tones()
        U.step, U.name, U.names = self.step.copy(), self.name.copy(), list(self.names)
        return U

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def is_(self, name):
        return self.name == self.index(name)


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


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, ramp='id_dusk'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the sky and the far range

def afterglow(T, x, y, rx, ry, lift, keep=None):
    """The afterglow low in the west: a soft lift of the dusk sky round (x, y), widest along the horizon. keep: a mask where the sky stays under the light pair's limit."""
    sky_ = T.is_('id_dusk')
    g = lift * np.exp(-((XX - x) / rx) ** 2 - ((YY - y) / ry) ** 2)
    s = T.step + whole(g, 4)
    if keep is not None:
        s = np.where(keep, np.minimum(s, SAFE_LIGHT['id_dusk']), s)
    T.step = np.where(sky_, s, T.step)


def far_range(T, skyline, foot):
    """The Owyhees: a long low blue range on the horizon, its skyline from (x, row) points with small soft bumps, a hair lighter at the rim where the afterglow lies behind it, darker toward its
    foot where the valley's dusk begins."""
    top = curve(skyline, XX) + 0.35 * (vn(XX, 0 * XX, 2.5, 31) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    s = 3.0 - 0.8 * ease((YY - top) / 3.0) + 0.3 * (vn(XX * 0.7, YY, 3.0, 33) - 0.5)
    T.put(on, 'id_boise_range', whole(s, 4))
    rim = on & (YY == np.round(top))
    T.put(rim, 'id_boise_range', whole(s + 0.75, 4))


# ---- the valley, the river's trees and the lights

def valley(T, horizon, town):
    """The valley floor after sunset: night blue, a little paler and warmer far off in the haze, with the city's faint warm glow lying over its middle (town: x, row, rx, ry)."""
    on = YY > horizon
    d = np.clip((YY - horizon) / 26.0, 0, 1)
    s = 3.4 - 1.5 * ease(d) + 0.25 * (vn(XX * 0.5, YY * 1.5, 4.0, 41) - 0.5)
    tx, ty, rx, ry = town
    s = s + 2.2 * np.exp(-((XX - tx) / rx) ** 2 - ((YY - ty) / ry) ** 2)
    T.put(on, 'id_boise_valley', whole(s, 4))
    T.put(on & (YY == horizon + 1), 'id_boise_valley', whole(s + 0.5, 4))      # the far edge of the valley, under the range: a thin line of haze


def ribbon_width(P, x):
    """The band of trees' half width at column x: wider toward us (lower in the panel)."""
    y = curve(P['river'], x)
    near = np.clip((y - P['horizon']) / (N - P['horizon']), 0, 1)
    return 0.55 + 2.1 * near


def ribbon(T, P):
    """The river's cottonwoods gone gold: a soft band winding across the valley, the gold strongest at its middle and on its upper (far) edge, its edges sinking into the valley's dusk;
    returns its core mask, where no city light is placed."""
    cy = curve(P['river'], XX)
    half = ribbon_width(P, XX)
    d = (YY - cy) / half
    lumpy = 0.35 * (vn(XX * 1.3, YY * 1.3, 2.0, 51) - 0.5)
    band = (np.abs(d) < 1.35 + lumpy) & (XX >= P['river'][0][0])
    near = np.clip((cy - P['horizon']) / (N - P['horizon']), 0, 1)
    s = 6.4 + 0.8 * near - 3.2 * np.clip(np.abs(d) - 0.45, 0, None) - 0.6 * (d > 0.3) + 0.5 * (vn(XX * 1.6, YY * 2.0, 1.8, 53) - 0.5)
    on = band & (T.is_('id_boise_valley'))
    T.put(on, 'id_boise_cottonwood', whole(np.clip(s, 1.6, 8.0), 4))
    return on & (np.abs(d) < 1.0)


def glints(T, P):
    """The sky's last light on the river inside its trees: a few short broken dashes along the band's middle."""
    for x0, n in P['glints']:
        for i in range(n):
            x = x0 + i
            y = int(round(curve(P['river'], np.array([x + 0.0]))[0] + 0.2))
            if T.is_('id_boise_cottonwood')[y, x]:
                T.dot(x, y, 'id_boise_range', 8.6 + 0.8 * (i == n // 2))


def light_list(T, P, avoid):
    """The city's lights: points on the valley floor, none touching another (not even at a corner), thickest by the river and in the city's middle, thinning toward the edges and the far side;
    (x, row, step, ramp). In a fixed order, so every build is the same."""
    tx, ty, rx, ry = P['town']
    put = []
    taken = np.zeros((N + 2, N + 2), bool)
    H = P['horizon']
    for i in range(4000):
        x, y = int(64 * _hash(float(i), 1.0, 61)), int(H + 2 + (N - H - 2) * _hash(float(i), 2.0, 61))
        if not (0 <= y < N) or avoid[y, x] or taken[y:y + 3, x:x + 3].any():
            continue
        near = np.clip((y - H) / (N - H), 0, 1)
        rv = abs(y - curve(P['river'], np.array([float(x)]))[0])
        patch = ease((vn(x * 0.9, y * 1.7, 5.0, 63) - 0.3) / 0.35)            # neighbourhoods and dark gaps (parks, fields, the bench)
        dens = (0.05 + 0.02 * near) * (0.1 + 0.9 * patch) + 0.15 * np.exp(-((x - tx) / rx) ** 2 - ((y - ty) / ry) ** 2) + 0.08 * np.exp(-(rv / 4.0) ** 2)
        if y <= H + 3:
            dens *= 0.6
        dens *= 1.0 - 0.45 * np.clip((y - (N - 12)) / 10.0, 0, 1)            # the foot of the hills right below us: older streets under trees, fewer lights
        if _hash(float(i), 3.0, 61) > dens:
            continue
        taken[y + 1, x + 1] = True
        r = _hash(float(i), 4.0, 61)
        cool = _hash(float(i), 5.0, 61) < 0.14
        step = 3.4 + 2.2 * near ** 0.7 + 3.4 * r ** 2.5
        if cool:
            step = max(step, 6.8)
        put.append((x, y, min(step, 9.2), 'id_boise_cool' if cool else 'id_lamp'))
    return put


def carpet(T, P, avoid):
    """The city's glow seen as grain: between the lights, a scatter of faint warm pixels on the valley floor, thickest where the lights are, a step or so above the floor, never bright enough to
    read as a light of its own."""
    tx, ty, rx, ry = P['town']
    H = P['horizon']
    near = np.clip((YY - H) / (N - H), 0, 1)
    patch = ease((vn(XX * 0.9, YY * 1.7, 5.0, 63) - 0.3) / 0.35)
    dens = 0.04 + 0.22 * patch * (0.4 + 0.6 * near) + 0.16 * np.exp(-((XX - tx) / rx) ** 2 - ((YY - ty) / ry) ** 2)
    grain = _hash(XX, YY, 67)
    on = T.is_('id_boise_valley') & ~avoid & (grain < dens) & (YY > H + 2)
    T.put(on, 'id_boise_valley', whole(T.step + 1.4 + 0.8 * _hash(XX, YY, 69), 4))


# ---- the spur, its trail and the sage

def spur(T, P):
    """The foothill spur on the left: dry grass after sunset, the face toward us in shade, paler near the crest where the open sky lights it and darker toward us, in long soft streaks that follow the
    slope; its crest and its western edge (right) rimmed by the afterglow; returns its mask."""
    on = poly(P['spur'])
    down = np.clip((YY - P['crest']) / (N - P['crest']), 0, 1)
    s = 3.4 - 1.6 * ease(down * 1.3) + 0.45 * (vn(XX * 0.35 + YY * 0.5, YY * 2.2, 3.0, 71) - 0.5) + 0.2 * (vn(XX * 1.1, YY * 2.6, 1.5, 73) - 0.5)
    T.put(on, 'id_boise_hill', whole(s, 4))
    top = on & ~np.roll(on, 1, axis=0)
    edge = on & ~np.roll(on, -1, axis=1) & (XX < N - 1)
    T.put(top, 'id_boise_hill', whole(s + 1.6, 4))           # the crest's lit rim
    T.put(edge & ~top, 'id_boise_hill', whole(s + 1.1, 4))   # the western edge, a softer rim
    return on


def trail_row(P, x):
    """The trail's upper row at column x, along its first (crest) stretch; a foot stands on the row below it, the trail's second row."""
    pts = [q for q in P['trail'] if q[1] <= P['trail'][3][1]]
    return int(round(np.interp(x, [q[0] for q in pts], [q[1] for q in pts])))


def trail(T, P):
    """The trail: a dusty band two rows deep along the crest, then down the lit flank in one long slant; its upper row lit, its lower row in the band's own shade."""
    pts = P['trail']
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 3) + 1
        for t in np.linspace(0, 1, n):
            x, y, w = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w0 + (w1 - w0) * t
            for k in range(int(round(w))):
                T.dot(x + k, y, 'id_boise_hill', 5.6)
            for k in range(int(round(w))):
                T.dot(x + k, y + 1, 'id_boise_hill', 4.6)


SAGE = {
    'wide': ['..lkl..', '.klllkk', 'kkjkkjk', '.jjjjj.'],
    'mid': ['.lkl.', 'kllkk', 'jkjjj'],
    'low': ['.lk.', 'kkjj'],
}


def sage(T, x, foot, kind='wide', light=0.0):
    """A sagebrush clump after sunset: a solid rounded blob wider than tall, its top a little lit."""
    T.sprite(SAGE[kind], x, foot, inks('id_sage', light))


def star(T, x, y):
    """The evening star in the west: one still pale pixel, no rays."""
    T.dot(x, y, 'id_boise_cool', 8.6)


# ---- the walkers and the dog

# Two walkers seen from behind and a little to the side, facing right toward the valley, the afterglow rimming their right edges. Letters: cap (c, C its band), hair (h), skin (s, z lit cheek),
# jacket (j, J lit edge, D shade), pack (p, P its strap), trousers (t, q shade), boots (b), the pointing hand (H).
WALKER = {
    'A': {   # 11 px: a blue knit cap, an orange shell, a dark day pack, charcoal trousers
        'stand': ['..ccc.', '..hhz.', '..hs..', '.PjjJ.', 'ppjjjJ', 'ppjjjJ', '.pjjjs', '..tq..', '..tq..', '..t.q.', '.bb.b.'],
        'point': ['..ccc...', '..hhz...', '..hs....', '.PjjJ...', 'ppjjjJJ.', 'ppjjjJJs', '.pjjj...', '..tq....', '..tq....', '..t.q...', '.bb.b...'],
    },
    'B': {   # 10 px: a mustard knit cap, long hair, a teal fleece, denim
        'stand': ['.ccc.', 'cccz.', 'hhs..', 'jjjJ.', 'jjjJ.', 'Djjjs', '.tq..', '.tq..', '.t.q.', 'bb.b.'],
        'turn': ['.ccc.', '.sccc', '..shh', '.jjjJ', '.jjjJ', 'sDjjj', '..tq.', '..tq.', '..t.q', '.bb.b'],
    },
}
WALKER_FACE = {
    'A': {   # 9 px
        'stand': ['.ccc.', '.hsz.', 'pjjJ.', 'pjjJ.', 'pjjjs', '.tq..', '.tq..', '.t.q.', 'bb.b.'],
        'point': ['.ccc...', '.hsz...', 'pjjJJ..', 'pjjJJs.', 'pjjj...', '.tq....', '.tq....', '.t.q...', 'bb.b...'],
    },
    'B': {   # 8 px
        'stand': ['.cc.', 'ccz.', 'hjJ.', 'jjJ.', 'Djjs', '.tq.', '.tq.', 'b.b.'],
        'turn': ['.cc.', '.scc', '.jjh', '.jjJ', 'sDjj', '.tq.', '.tq.', 'b.b.'],
    },
}
WALKER_INK = {
    'A': dict(c=('id_denim', 3.0), h=('id_fur', 0.6), s=('id_skin', 2.0), z=('id_skin', 3.0), j=('id_orange', 4.0), J=('id_orange', 5.4), D=('id_orange', 2.8),
              p=('id_steel', 1.8), P=('id_steel', 3.6), t=('id_steel', 3.4), q=('id_steel', 4.4), b=('id_fur', 1.2)),
    'B': dict(c=('id_yellow', 4.0), h=('id_fur', 3.0), s=('id_skin', 6.6), z=('id_skin', 7.6), j=('id_teal', 3.2), J=('id_teal', 4.6), D=('id_teal', 2.2),
              t=('id_denim', 2.6), q=('id_denim', 3.4), b=('id_fur', 1.4)),
}

# The dog, side on, facing right: a tan coat (b, B its lit back), a darker saddle (d), the raised head (h) with a dark ear (e) and nose (n), the tail held up (t), legs (l). Poses: stand, two trot
# strides, sniff (head down to the ground), and look (head turned back over its shoulder).
DOG = {
    'stand': ['.....e.', 't...hhn', '.BBBBh.', '.bddb..', '.l.ll..'],
    'trot1': ['.....e.', 't...hhn', '.BBBBh.', '.bddb..', 'l...l.l'],
    'trot2': ['.....e.', 't...hhn', '.BBBBh.', '.bddb..', '..ll.l.'],
    'sniff': ['t......', '.BBBB..', '.bddbe.', '.l.lhhn'],
    'look': ['....e..', 't..hh..', '.BBBBh.', '.bddb..', '.l.ll..'],
}
DOG_FACE = {
    'stand': ['....e.', 't..hhn', '.BBBh.', '.l.l..'],
    'trot1': ['....e.', 't..hhn', '.BBBh.', 'l..l.l'],
    'trot2': ['....e.', 't..hhn', '.BBBh.', '.ll.l.'],
    'sniff': ['t.....', '.BBBe.', '.l.hhn'],
    'look': ['...e..', 't.hh..', '.BBBh.', '.l.l..'],
}
DOG_INK = dict(b=('id_fur', 6.4), B=('id_fur', 7.6), d=('id_fur', 4.6), h=('id_fur', 7.2), e=('id_fur', 3.0), n=('id_fur', 0.6), t=('id_fur', 6.8), l=('id_fur', 5.2))


def walker(T, art, who, x, foot, pose):
    rows = (WALKER if art else WALKER_FACE)[who][pose]
    T.sprite(rows, x, foot, WALKER_INK[who])


def dog(T, art, x, foot, pose, flip=False):
    T.sprite((DOG if art else DOG_FACE)[pose], x, foot, DOG_INK, flip=flip)


DOG_STEPS = 5                         # trail places the dog trots on and back, one a pose


def dog_at(p):
    """The dog's trail place, drawing and facing at pose p: it stands leading, trots on along the crest one place a pose, sniffs at the sage there, looks back, trots back to the walkers, and
    turns to lead again."""
    n = DOG_STEPS
    out, back = 6 + n, 6 + n + 8
    if p < 6:
        return 0, 'stand', False
    if p < out:
        k = p - 5
        return k, 'trot1' if k % 2 else 'trot2', False
    if p < out + 6:
        return n, 'sniff', False
    if p < out + 8:
        return n, 'look', False
    if p < back + n:
        k = n - (p - back + 1)
        return k, 'trot1' if k % 2 else 'trot2', True
    if p < back + n + 3:
        return 0, 'stand', True
    return 0, 'stand', False


POINT = range(13, 23)                 # the walker in orange points down at the river
TURN = range(15, 24)                  # the walker in teal turns to look


# ---- the picture

PLAN = {
    True: dict(
        art=True,
        sky=[(0, 1.2), (6, 2.0), (14, 3.2), (20, 4.4), (25, 5.6), (29, 6.6), (31, 7.0)],
        glow=(60, 30, 26, 7, 1.4),
        horizon=31,
        range_=[(-2, 30.0), (8, 29.7), (16, 29.3), (24, 28.6), (31, 27.6), (37, 26.4), (42, 25.9), (46, 26.3), (51, 25.4), (55, 24.6), (59, 25.2), (63, 26.2), (66, 26.8)],
        town=(50, 46, 12, 8),
        river=[(30, 51.0), (35, 47.6), (40, 46.6), (45, 47.8), (50, 46.0), (55, 42.4), (60, 40.6), (66, 39.2)],
        glints=((41, 1), (49, 1), (58, 1)),
        spur=[(-1, 32.2), (10, 33.2), (20, 34.5), (28, 35.9), (34, 37.9), (38, 40.6), (42, 45.0), (46, 52.0), (49, 60.0), (51, 64.5), (-1, 64.5)],
        crest=34,
        trail=[(-1, 34.2, 3), (10, 35.2, 3), (20, 36.5, 3), (28, 37.9, 3), (32, 39.6, 2), (35, 43.0, 2), (38, 48.0, 2), (41, 54.0, 2), (36, 59.0, 2), (30, 64.0, 3)],
        dog_x=22,
        walkers=(('A', 5), ('B', 15)),
        sage=[(2, 46, 'mid'), (7, 47, 'low'), (19, 55, 'mid'), (30, 45, 'low')],
        star=(57, 12),
    ),
    False: dict(
        art=False,
        sky=[(0, 1.2), (6, 2.2), (14, 3.3), (25, 4.6), (30, 5.6), (35, 6.6), (37, 7.0)],
        glow=(62, 36, 22, 6, 1.4),
        horizon=37,
        range_=[(-2, 36.0), (10, 35.7), (20, 35.3), (29, 34.6), (36, 33.7), (42, 33.0), (47, 33.2), (52, 32.4), (56, 31.9), (60, 32.4), (66, 33.4)],
        town=(50, 51, 11, 7),
        river=[(27, 57.0), (32, 53.2), (37, 52.2), (42, 53.4), (47, 51.6), (52, 48.2), (58, 46.0), (66, 44.6)],
        glints=((40, 1), (54, 1)),
        spur=[(-1, 38.6), (10, 39.4), (18, 40.4), (25, 41.6), (30, 43.4), (34, 46.6), (38, 52.0), (42, 58.0), (45, 64.5), (-1, 64.5)],
        crest=40,
        trail=[(-1, 40.6, 3), (10, 41.4, 3), (18, 42.4, 3), (25, 43.6, 2), (29, 45.6, 2), (32, 49.0, 2), (35, 54.0, 2), (31, 59.0, 2), (28, 64.0, 2)],
        dog_x=18,
        walkers=(('A', 4), ('B', 12)),
        sage=[(2, 51, 'mid'), (14, 58, 'mid'), (25, 49, 'low')],
        star=(58, 11),
    ),
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)
TEXT_BOX = (XX >= 16) & (XX <= 46) & (YY >= 3) & (YY <= 25)     # every pixel the clock and date may light, and a pixel round
TWINKLE = 9                                                       # how many of the lights twinkle, slowly


_STILL = {}


def still(art):
    """The still picture as tones, and the city's lights."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    gx, gy, grx, gry, gl = P['glow']
    afterglow(T, gx, gy, grx, gry, gl, keep=None if art else TEXT_BOX)
    H = P['horizon']
    far_range(T, P['range_'], H)
    valley(T, H, P['town'])
    core = ribbon(T, P)
    glints(T, P)
    on = spur(T, P)
    trail(T, P)
    for x, foot, kind in P['sage']:
        sage(T, x, foot, kind)
    star(T, *P['star'])
    uncross(T)
    avoid = on | core | T.is_('id_dusk') | T.is_('id_boise_range') | (YY <= H + 1)
    avoid = avoid | np.roll(on, -1, axis=1) | np.roll(on, 1, axis=0)          # keep a pixel of dusk between the spur's edge and any light
    row = trail_row(P, P['dog_x'])
    avoid = avoid | ((XX >= P['dog_x'] - 2) & (XX <= P['dog_x'] + DOG_STEPS + 9) & (YY >= row - 7) & (YY <= row + 2))   # no light beside the dog's head on its way
    carpet(T, P, avoid)
    L = light_list(T, P, avoid)
    _STILL[art] = (T, L)
    return _STILL[art]


def twinkle(i, p):
    """A light's slow twinkle: its own period of 16 or 32 poses (4.8 or 9.6 s), a soft swing of under a step."""
    period = (16, 32, 16, 32)[i % 4]
    return 0.8 * np.sin(2 * np.pi * (p / period + 0.29 * i))


def scene(art, p=0):
    P = PLAN[art]
    T, L = still(art)
    T = T.copy()
    tw = [i for i in range(len(L)) if (i * 7) % max(1, len(L) // TWINKLE) == 0][:TWINKLE]
    for i, (x, y, s, ramp) in enumerate(L):
        T.dot(x, y, ramp, s + (twinkle(i, p) if i in tw else 0.0))
    # the dog, on its trail place
    k, pose, left = dog_at(p)
    w = len((DOG if art else DOG_FACE)[pose][0])
    dx = P['dog_x'] + k - (w - 5 if left else 0)
    dog(T, art, dx, trail_row(P, dx + w / 2.0) + 1, pose, flip=left)
    for who, x in P['walkers']:
        foot = trail_row(P, x + 2.5) + 1
        pose = 'stand'
        if who == 'A' and p in POINT:
            pose = 'point'
        if who == 'B' and p in TURN:
            pose = 'turn'
        walker(T, art, who, x, foot, pose)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'foothill dusk')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT_LIGHT for n, v in SAFE_LIGHT.items() for i in range(round(v * 10) + 1)) >= 4.55
    skies = {'boise dusk': [(y, pk.shade('id_dusk', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
