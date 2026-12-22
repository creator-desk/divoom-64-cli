"""cotswold-frost: honey-stone cottages along a stream in Bibury at sunrise, every twig white with frost, chimney smoke going straight up, ducks on the water; United Kingdom, the opener, on a 64x64 LED panel.

The picture. A row of old Cotswold cottages runs from the near left back into the picture beside a clear shallow stream, seen from low on the water meadow opposite. Rubble limestone, steep
sagging stone-tile roofs, front gables of unlike width and height, a few small unequal windows and one lit from inside. The first sun, low behind us and to the right, has reached the gables,
the roofs and the chimneys and turned them honey gold; the lower walls, the low stone wall with its cap of frost, the meadow and the far woods are still in blue frost shade, and so is every
roof slope that looks away from the sun. A bare tree stands on the meadow, each twig white with rime, cream gold where the sun touches its crown. Smoke climbs straight up from the chimneys in
still air, blue below and gold above. The stream gives it all back, darker.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The sun's lower edge creeps down the walls and the tree for half the loop and gently back, while a pair of mallards (three on the face)
swims from right to left through the reflections and a twig lets go a little frost, which falls glittering. Frame 0: the pair in the middle, the sun on the gables.

The face. The sky holds the clock; the gables stay below row 27, and only one chimney's smoke and the tree's crown rise beside the text, in the side columns.

The place. Bibury's cottages are random rubble limestone under stone slate, with low eaves, gables rising from the eaves and mostly plain chimneys (the statutory listing), and the Coln runs along
them past a water meadow kept for wildfowl. The row here is an invented one in that manner, not Arlington Row itself, and the view is not the well-known one from its foot.

Scale. One pinhole camera per version; its eye stands 1.85 m over the water, 1.45 over the cottages' sills. Art: f = 56 px a metre at 1 m, horizon on row 37; the near cottage 15-17 m away (3.5-3.9 px
a metre: eaves 3.5 m, its gable 7.2 m high = 25 rows and 4.4 m wide, doors 1.8 m = 6 rows), the farthest about 34 m; the swimming pair 5-5.5 m away (0.55 m = 6 px, drawn 8 with bill and tail),
the third duck 9 m (3.3 px, drawn 6 so that it reads); the tree 15 m away, 11.5 m tall. Face: f = 38, horizon on row 44, the same row (2.3 px a metre at the near gable), three ducks 3-5 px, drawn 6.

The sun. 6.5 degrees up; its light meets the fronts square and only grazes the near sides of the gables.

Set here for the series: the uk_* ramps and the text pairs (see "Set by the opener of the United Kingdom" in the brief), `Camera.mirrored`, `Solid` (flat faces traced with a depth test, their
sunlight and cast shadows), `Row`, `cottage`, `openings`, `sun_line`, `branches` and `tree` (a frosted tree), `smoke`, `meadow`, `DUCKS`, `ripples`, `falling_frost`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cotswold-frost'
FRAMES, SPEED = 48, 200
META = {"title": "Cotswold Frost", "category": "creative",
        "description": "Sunrise on a frosty morning in Bibury: honey-stone cottages along a clear stream, every twig white, chimney smoke going straight up and ducks swimming through the reflections. "
                       "#cotswolds #england #pixelart"}
# the series' text pairs: dark for pale winter skies, light for dusk, sunset and lamplight
TEXT = ('#081640', '#4C0C2A')
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    # ---- skies
    # winter dawn away from or beside the sun: slate blue (0-2), blue-grey (3-5), rose (6-7), honey cream (8-10)
    'uk_dawn': pk.make_ramp(['#34466E', '#5E759E', '#8A9FC2', '#C2B4C4', '#F0CDB0', '#FFECC8']),
    # pale cold winter blue
    'uk_day': pk.make_ramp(['#2C4468', '#4C6E96', '#7698BA', '#A4BED2', '#D0DEE2', '#F4F2E8']),
    # low gold over the moor and the plain: slate (0-1), mauve grey (2-3), amber (4-5), honey (6-8), cream (9-10)
    'uk_honey': pk.make_ramp(['#3C4260', '#746C80', '#B49080', '#E4B474', '#FAD690', '#FFF0C8']),
    # sunset over the sea: violet (0-3), rose (4-5), apricot (6-8), pale gold (9-10)
    'uk_sunset': pk.make_ramp(['#2A2450', '#544078', '#965A80', '#DC7E6C', '#FAB070', '#FFE2A8']),
    # dusk: slate blue overhead (0-4), mauve (5-6), rose at the horizon (7-9)
    'uk_dusk': pk.make_ramp(['#141C38', '#243256', '#405078', '#746C90', '#BC8494', '#F2B49C']),
    # mist on river and moor: blue in shade, cream where the sun is in it
    'uk_mist': pk.make_ramp(['#4A5876', '#7082A0', '#98A8BE', '#C0C6CE', '#E6DCCC', '#FFF2DC']),
    # ---- ground
    # hoar frost: blue shade (0-4), pale blue (5), honey (7-8), honey white (9-10)
    'uk_frost': pk.make_ramp(['#24345C', '#45608E', '#7492BC', '#AFC2DA', '#F4D9A8', '#FFF3D4']),
    # snow: violet blue shade, rose in pink light, cream
    'uk_snow': pk.make_ramp(['#2E3A66', '#5A6CA0', '#8E9CC8', '#C8BCD6', '#F4CCC6', '#FFEEDC']),
    # winter grass under frost: blue-green shade, sage, straw gold in the sun
    'uk_grass': pk.make_ramp(['#16283A', '#2C4A56', '#4C6E6A', '#7E9474', '#B8B678', '#ECE0A8']),
    # moor: heather brown to tawny gold
    'uk_moor': pk.make_ramp(['#22202E', '#443A46', '#6C5648', '#9A7848', '#CCA460', '#F2D89C']),
    'uk_sand': pk.make_ramp(['#2C3040', '#565460', '#8A7E74', '#B8A284', '#DEC8A0', '#FAECCC']),
    # ---- water
    # a clear shallow chalk stream: deep blue-green, weed green, the sky at 6-10
    'uk_stream': pk.make_ramp(['#0E2234', '#1C3E50', '#32606C', '#5C8890', '#98B4B8', '#DCE4DA']),
    # the Thames: grey-green to pearl
    'uk_thames': pk.make_ramp(['#141E2A', '#2A3A46', '#46585E', '#6E7E7E', '#A6ACA2', '#E4DCC6']),
    # the green Atlantic swell, light through it at 6-8
    'uk_swell': pk.make_ramp(['#08202A', '#10404A', '#1C665E', '#40927A', '#88C0A0', '#D6ECCC']),
    'uk_sea': pk.make_ramp(['#101C34', '#203654', '#3A5674', '#627E94', '#9CB0B8', '#DCE0DA']),
    # foam: blue shade, white, cream; tint it toward the sky's ramp
    'uk_foam': pk.make_ramp(['#33486A', '#647E9C', '#98AEC0', '#C8D4D6', '#ECEAE0', '#FFFAEC']),
    # ---- stone
    # Cotswold limestone: blue-violet in frost shade (0-4), honey in the sun (6-8), cream gold (9-10)
    'uk_honeystone': pk.make_ramp(['#1E2A4E', '#3E4C74', '#6E7898', '#BE8E62', '#EEBA66', '#FFE4A4']),
    # stone-tile roofs: slate blue shade, lichen brown, honey grey in the sun
    'uk_stonetile': pk.make_ramp(['#1C2744', '#384868', '#5E6E8C', '#8E7064', '#C4905C', '#F0CE90']),
    # pale northern limestone (Ribblehead, Hadrian's Wall)
    'uk_limestone': pk.make_ramp(['#262C40', '#4C5468', '#7C808C', '#ACA496', '#DCCCA6', '#FAEECC']),
    'uk_basalt': pk.make_ramp(['#0C1018', '#1E2630', '#38424A', '#62645E', '#9E947C', '#DECCA2']),
    'uk_sarsen': pk.make_ramp(['#20263A', '#40485C', '#686C78', '#989082', '#CEB88E', '#F6E4BA']),
    'uk_granite': pk.make_ramp(['#22242E', '#444854', '#70727A', '#A09C98', '#CEC4B4', '#F4EAD6']),
    # clay pantiles and red brick
    'uk_pantile': pk.make_ramp(['#2A1A2E', '#5A2C3A', '#94423A', '#C46444', '#E69260', '#FACC9C']),
    'uk_brick': pk.make_ramp(['#28182A', '#522A38', '#80423E', '#AC6450', '#D29272', '#F2C8A4']),
    # ---- trees and reeds
    # bare twigs: plum brown, grey-brown, frosted at 8-10
    'uk_twig': pk.make_ramp(['#1E1A2C', '#3A3244', '#5E5058', '#8A7468', '#BCA488', '#EEDCB8']),
    'uk_bark': pk.make_ramp(['#161424', '#2C2838', '#4A4148', '#6E5E54', '#A08664', '#DCBE8A']),
    'uk_reed': pk.make_ramp(['#262436', '#4C4648', '#7C6A4C', '#AE9054', '#DCC07A', '#F8E8B8']),
    'uk_evergreen': pk.make_ramp(['#0C1822', '#162E34', '#264A44', '#40684E', '#728E60', '#B4BE88']),
    # ---- made things
    'uk_iron': pk.make_ramp(['#0A0C18', '#1A1E2E', '#303646', '#50545E', '#848078', '#C8B898']),
    # painted bridge blue
    'uk_steelblue': pk.make_ramp(['#101E3C', '#1E3C68', '#346496', '#6494BA', '#A4C2D2', '#E6ECE4']),
    'uk_white': pk.make_ramp(['#34405E', '#66769A', '#98A6BE', '#CACED2', '#EEE6D6', '#FFFAEA']),
    # rust-red sails
    'uk_sail': pk.make_ramp(['#26121E', '#542028', '#8A342C', '#B85636', '#DE8A54', '#F8C692']),
    'uk_wood': pk.make_ramp(['#181420', '#342A34', '#584640', '#84684E', '#B69468', '#E8CE9C']),
    'uk_hull': pk.make_ramp(['#0C1626', '#183048', '#28506A', '#547E8C', '#9CB6B4', '#EEEEDE']),
    # an invented engine's dark plum-slate paint, no railway's green, black, blue or maroon
    'uk_engine': pk.make_ramp(['#0E0C18', '#221C34', '#3A3050', '#5C4C68', '#94807C', '#DCC8A0']),
    # lamps and lit windows: dim (0-3), amber (4-6), bright (7-10)
    'uk_lamp': pk.make_ramp(['#3A2230', '#824630', '#CE7E30', '#FCB848', '#FFDE90', '#FFF8E0']),
    # steam and smoke: blue below, gold where they reach the sun
    'uk_steam': pk.make_ramp(['#38466A', '#647698', '#96A6BE', '#CCCACC', '#F8DCAC', '#FFF6E0']),
    'uk_smoke': pk.make_ramp(['#3A4A70', '#5C6E96', '#8494B4', '#B8AEB8', '#F0C896', '#FFE8C0']),
    # house paints
    'uk_paint_red': pk.make_ramp(['#2A1230', '#661C34', '#A4302E', '#D25440', '#F08E68', '#FFCCA8']),
    'uk_paint_yellow': pk.make_ramp(['#3A3048', '#7A6048', '#BC9038', '#E8BC48', '#FADC84', '#FFF4C8']),
    'uk_paint_blue': pk.make_ramp(['#141E48', '#243E7A', '#3E68A8', '#6E98C4', '#AACADC', '#E8F0EA']),
    'uk_paint_green': pk.make_ramp(['#10242E', '#1E4844', '#357058', '#669A70', '#A6C69A', '#E4EECC']),
    'uk_paint_rose': pk.make_ramp(['#34223E', '#6A425E', '#A66A7C', '#D49894', '#F2C4B0', '#FFE8D4']),
    # ---- living things
    'uk_sheep': pk.make_ramp(['#282A3A', '#525266', '#86828A', '#B8AE9E', '#E4D4B0', '#FCF0D2']),
    # reindeer: grey-brown bodies (2-5), pale necks (7-9)
    'uk_reindeer': pk.make_ramp(['#201C2A', '#42383E', '#6A5A52', '#968470', '#C8B69C', '#F2E6D0']),
    'uk_pony': pk.make_ramp(['#1A121A', '#3A2428', '#643E30', '#926042', '#C49668', '#F0D2A4']),
    'uk_seal': pk.make_ramp(['#1E222E', '#40464E', '#6C6E6E', '#9E9A8E', '#D0C6AE', '#FAF2DC']),
    'uk_gull': pk.make_ramp(['#1E2436', '#4A566C', '#7E8CA0', '#B4BEC6', '#E4E2D8', '#FFFAEE']),
    # mallard browns: dark (0-2), brown (3-6), buff breast and pale flank (7-10)
    'uk_duck': pk.make_ramp(['#14121C', '#34282A', '#5E4634', '#8C6C4A', '#C0A27C', '#EEDFC2']),
    # a drake's head, dark green with a sheen
    'uk_drake': pk.make_ramp(['#08161C', '#0E3030', '#16544A', '#2C7E62', '#6AAE84', '#C0E0B4']),
    'uk_bill': pk.make_ramp(['#3A2A2A', '#7A5628', '#B88A2C', '#E0B840', '#F4DA7C', '#FFF2C0']),
    'uk_jackdaw': pk.make_ramp(['#06080E', '#141824', '#282E3C', '#484E5E', '#7C828E', '#BEBEBC']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'uk_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'uk_cloth_red': pk.make_ramp(['#34102E', '#701632', '#AE2632', '#DC4C3C', '#F88E6C', '#FFD8BE']),
    'uk_cloth_yellow': pk.make_ramp(['#4E2E3C', '#966034', '#D89A30', '#FAC84C', '#FFE692', '#FFF8D6']),
    'uk_cloth_green': pk.make_ramp(['#0E2428', '#184A38', '#2A6E42', '#549A50', '#9AC67E', '#E2F0C8']),
    'uk_cloth_teal': pk.make_ramp(['#0E2A4E', '#145A78', '#208E94', '#58BEB0', '#A6E0CC', '#ECF8EA']),
    'uk_cloth_navy': pk.make_ramp(['#0C1230', '#1A2650', '#304476', '#5C74A2', '#9CB0CC', '#E4EAEE']),
    'uk_cloth_plum': pk.make_ramp(['#201240', '#46286A', '#744492', '#A67CBC', '#D6B6DC', '#F6ECF2']),
})
FINE = ('uk_dawn', 'uk_day', 'uk_honey', 'uk_sunset', 'uk_dusk', 'uk_mist', 'uk_frost', 'uk_snow', 'uk_stream', 'uk_thames', 'uk_swell', 'uk_sea', 'uk_foam')   # quarter steps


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



# ---- the camera and the sun

class Camera:
    """A pinhole at the eye, looking level: f px a metre at 1 m; the horizon on row `horizon`; the eye `eye` m above Y = 0; the axis on column cx. World: X right, Y up, Z away.
    `mirrored(level)` is the same eye's view of the world turned upside down about still water at Y = level: what the water shows."""

    def __init__(self, f, horizon, eye=1.7, cx=31.5, flip=None):
        self.f, self.h, self.eye, self.cx, self.flip = f, horizon, eye, cx, flip

    def mirrored(self, level):
        return Camera(self.f, self.h, self.eye, self.cx, flip=level)

    def up(self, y):
        return y if self.flip is None else 2 * self.flip - y

    def row(self, y, z):
        return self.h - self.f * (self.up(y) - self.eye) / z

    def col(self, x, z):
        return self.cx + self.f * x / z

    def per(self, z):
        return self.f / z

    def ground(self, y=0.0):
        """The world (X, Z) of level ground at height y seen by each pixel; Z is huge at and above the horizon."""
        d = np.maximum(YY - self.h, 1e-3)
        z = self.f * (self.eye - y) / d
        return (XX - self.cx) * z / self.f, z


# the sun: 6.5 degrees up, behind the camera and to the right. It meets the cottages' fronts square and only grazes the near sides of their gables, which keep their frost.
SUN_UP = np.radians(6.5)
SUN = np.array([0.76 * np.cos(SUN_UP), np.sin(SUN_UP), -0.65 * np.cos(SUN_UP)])


def sun_line(P, h):
    """The height above which the first sun reaches at the points P (..., 3): h over the row's near corner, falling away from the sun, its edge softly uneven as the far trees behind us
    leave it."""
    away = -(P[..., 0] * SUN[0] + P[..., 2] * SUN[2]) / np.hypot(SUN[0], SUN[2])
    along = P[..., 0] * 0.66 + P[..., 2] * 0.75
    return h - np.tan(SUN_UP) * (away - 17.0) + 0.34 * np.sin(along * 0.9 + 0.6) + 0.22 * np.sin(along * 2.3)


# ---- solid things, traced pixel by pixel

class Solid:
    """Flat faces in the world, each a convex polygon of (X, Y, Z) corners with a material, seen through a camera with a depth test, so that gables, roofs and chimneys meet as they should.
    `see` gives for each pixel the face, its point and depth; `lit` says where the sun reaches it."""

    def __init__(self):
        self.faces = []

    def face(self, pts, mat, **k):
        p = np.array(pts, float)
        n = np.cross(p[1] - p[0], p[-1] - p[0])
        n = n / np.linalg.norm(n)
        self.faces.append(dict(p=p, n=n, mat=mat, **k))

    def see(self, cam):
        idx = np.full((N, N), -1)
        depth = np.full((N, N), 1e9)
        P = np.zeros((N, N, 3))
        ray = np.stack([(XX - cam.cx) / cam.f, (cam.h - YY) / cam.f, np.ones((N, N))], -1)
        for i, fc in enumerate(self.faces):
            q = fc['p'].copy()
            n = fc['n'].copy()
            if cam.flip is not None:
                q[:, 1] = 2 * cam.flip - q[:, 1]
                n = n * [1, -1, 1]
            on = poly([(cam.cx + 0.5 + cam.f * x / z, cam.h + 0.5 - cam.f * (y - cam.eye) / z) for x, y, z in q])
            if not on.any():
                continue
            den = ray @ n
            den = np.where(np.abs(den) < 1e-9, 1e-9, den)
            z = ((q[0] - [0, cam.eye, 0]) @ n) / den
            m = on & (z < depth - 1e-6) & (z > 0.5)
            idx[m], depth[m] = i, z[m]
            pt = ray * z[..., None] + [0, cam.eye, 0]
            if cam.flip is not None:
                pt[..., 1] = 2 * cam.flip - pt[..., 1]
            P[m] = pt[m]
        return idx, P, depth

    def lit(self, idx, P):
        """The pixels whose face looks toward the sun and whose ray to it meets no other face."""
        out = np.zeros((N, N), bool)
        on = idx >= 0
        nrm = np.array([f['n'] for f in self.faces])
        eye = np.array([0, 1.4, 0])
        sign = np.sign(np.einsum('ij,ij->i', nrm, eye - np.array([f['p'][0] for f in self.faces])))
        nrm = nrm * sign[:, None]
        face_on = (nrm @ SUN) > 0.12
        out[on] = face_on[idx[on]]
        ys, xs = np.nonzero(out)
        pts = P[ys, xs] + SUN * 0.06
        dark = np.zeros(len(ys), bool)
        for fc in self.faces:
            n = fc['n']
            den = SUN @ n
            if abs(den) < 1e-6:
                continue
            t = ((fc['p'][0] - pts) @ n) / den
            hit = t > 0.05
            q = pts + SUN * t[:, None]
            inside = np.ones(len(ys), bool)
            k = len(fc['p'])
            for a in range(k):
                e = np.cross(fc['p'][(a + 1) % k] - fc['p'][a], q - fc['p'][a]) @ n
                inside &= e >= 0
            dark |= hit & inside
        out[ys[dark], xs[dark]] = False
        return out


class Row:
    """The cottages' line on the ground: `at` its near corner (X, Z), `head` the way it runs back into the picture (degrees from straight ahead, to the right). A point (s, y, t) is s m
    along the line, y m up and t m out from it toward the stream."""

    def __init__(self, at, head):
        a = np.radians(head)
        self.o = np.array([at[0], 0.0, at[1]])
        self.u = np.array([np.sin(a), 0.0, np.cos(a)])
        self.n = np.array([np.cos(a), 0.0, -np.sin(a)])

    def __call__(self, s, y, t=0.0):
        return self.o + self.u * s + self.n * t + np.array([0.0, y, 0.0])

    def plan(self, X, Z):
        """(s, t) of points on the ground."""
        dx, dz = X - self.o[0], Z - self.o[2]
        return dx * self.u[0] + dz * self.u[2], dx * self.n[0] + dz * self.n[2]


def cottage(W, R, s0, s1, eave, ridge, depth=5.4, t=0.0, sag=0.22, gables=(), chimneys=(), strips=7):
    """An old Cotswold cottage into the Solid W on the Row R: rubble walls, a steep stone-tile roof whose ridge sags by `sag` m in the middle, gables (centre s, width, apex height,
    how far they stand out) rising from the front wall, each with its own little steep roof running back into the main one, chimneys (s, height above the ridge, width)."""
    tr = t - depth / 2
    over = 0.22

    def ry(s):
        q = (s - s0) / (s1 - s0)
        return ridge - sag * np.sin(np.pi * q) + 0.05 * np.sin(9 * q + s0)

    W.face([R(s0, 0, t), R(s1, 0, t), R(s1, eave, t), R(s0, eave, t)], 'wall')
    W.face([R(s0, 0, t - depth), R(s0, 0, t), R(s0, eave, t), R(s0, ridge, tr), R(s0, eave, t - depth)], 'wall')
    ed = [s0 + (s1 - s0) * i / strips for i in range(strips + 1)]
    for a, b in zip(ed, ed[1:]):
        W.face([R(a, eave - 0.12, t + over), R(b, eave - 0.12, t + over), R(b, ry(b), tr), R(a, ry(a), tr)], 'roof', foot=eave, top=ridge)
    for sc, w, ap, out in gables:
        f = t + out
        W.face([R(sc - w / 2, 0, f), R(sc + w / 2, 0, f), R(sc + w / 2, eave, f), R(sc, ap, f), R(sc - w / 2, eave, f)], 'wall')
        W.face([R(sc - w / 2, 0, t), R(sc - w / 2, 0, f), R(sc - w / 2, eave, f), R(sc - w / 2, eave, t)], 'wall')
        back = tr
        for side in (-1, 1):
            e = sc + side * (w / 2 + 0.14)
            W.face([R(e, eave - 0.2, f + 0.16), R(sc, ap + 0.12, f + 0.16), R(sc, ap + 0.12, back), R(e, eave - 0.2, back)], 'side' if side < 0 else 'roof', foot=eave, top=ap)
    for s, h, w in chimneys:
        b, d = ry(s) - 0.7, 0.36
        tp = ry(s) + h
        W.face([R(s - w / 2, b, tr + d), R(s + w / 2, b, tr + d), R(s + w / 2, tp, tr + d), R(s - w / 2, tp, tr + d)], 'stack', cap=tp)
        W.face([R(s - w / 2, b, tr - d), R(s - w / 2, b, tr + d), R(s - w / 2, tp, tr + d), R(s - w / 2, tp, tr - d)], 'stack', cap=tp)


def paint_solid(T, W, R, cam, h):
    """Lay the Solid's materials: honey where the first sun reaches, blue frost shade elsewhere."""
    idx, P, depth = W.see(cam)
    on = idx >= 0
    if not on.any():
        return on, depth
    line = sun_line(P, h)
    sun = W.lit(idx, P) & (P[..., 1] > line)
    sun = tidy(sun) & on
    edge = sun & (P[..., 1] < line + 0.42)                 # the first light at its lower edge is dimmer and rosier
    mats = np.array([f['mat'] for f in W.faces])
    m = np.where(on, mats[np.clip(idx, 0, None)], '')
    s, _ = R.plan(P[..., 0], P[..., 2])
    y = P[..., 1]
    stone = vn(s * 2.4, y * 3.4, 1.0, 5) - 0.5
    big = vn(s * 0.7, y * 0.8, 1.0, 8) - 0.5
    wall = on & ((m == 'wall') | (m == 'stack'))
    T.put(wall, 'uk_honeystone', whole(2.8 + 1.0 * stone + 0.5 * big, 2))
    T.put(wall & sun, 'uk_honeystone', whole(7.7 + 1.7 * stone + 0.6 * big, 2))
    T.put(wall & edge, 'uk_honeystone', whole(6.0 + 0.6 * stone, 2))
    dry = on & (m == 'dry')
    T.put(dry, 'uk_honeystone', whole(2.4 + 1.8 * (vn(s * 2.6, y * 7.0, 1.0, 15) - 0.5), 2))
    v = -1 if cam.flip is not None else 1
    T.put(on & (m == 'cap'), 'uk_frost', whole(5.0 + 0.8 * stone, 4))
    T.put(dry & ~shifted(on & ((m == 'dry') | (m == 'cap')), 0, v), 'uk_frost', whole(5.4 + 0.8 * stone, 4))       # frost along the wall's head
    ends = on & (m == 'wall') & ~sun
    nrm = np.array([f['n'] for f in W.faces])
    side = np.abs(nrm @ R.u) > 0.8                         # the walls that look back along the row are a step darker
    T.lift(ends & side[np.clip(idx, 0, None)], -0.9)
    # stone tiles in courses that shrink toward the ridge; hoar frost on every slope the sun has not reached, and a few late patches of it in the sun
    roof = on & ((m == 'roof') | (m == 'side'))
    tile = vn(s * 1.1, np.floor(y * 2.6) * 1.7, 1.0, 12) - 0.5
    T.put(roof, 'uk_frost', whole(3.8 + 1.0 * tile + 0.5 * big, 4))
    T.put(roof & (tile < -0.28), 'uk_stonetile', 3.6)
    T.put(roof & (m == 'side'), 'uk_frost', whole(4.6 + 0.9 * tile, 4))
    T.put(roof & sun, 'uk_stonetile', whole(6.7 + 1.3 * tile + 0.8 * big, 2))
    T.put(roof & sun & (big > 0.2) & (tile > 0.05), 'uk_frost', 7.6)
    T.put(roof & edge, 'uk_stonetile', whole(5.6 + 0.8 * tile, 2))
    # a gable stands in front of the roof behind it: a darker line of tiles along its slopes, and a dark line under each eave
    front = wall & (np.abs(nrm @ R.n) > 0.8)[np.clip(idx, 0, None)]
    beside = roof & (shifted(front, 0, -v) | shifted(front, 1, 0) | shifted(front, -1, 0)) & ~shifted(front, 0, v)
    near = depth < 26
    T.put(beside & sun & near, 'uk_stonetile', 4.6)
    T.lift(front & shifted(roof, 0, v) & near & (y < 4.4), -1.2)
    return on, depth


def openings(T, R, cam, items, h, solid_depth):
    """Windows and doors set by hand at their places on the row: (kind, s, y of the sill, t, w px, h px). A window is dark old glass under a stone lintel with one mullion where it is
    3 px wide; 'lamp' is lit from inside; a door is old oak. In a mirrored camera they hang upside down."""
    for kind, s, y, t, w, hh in items:
        P = R(s, y, t)
        c, r = cam.col(P[0], P[2]), cam.row(y, P[2])
        x0 = int(round(c - (w - 1) / 2))
        r = int(round(r))
        up = cam.flip is None
        g = box(x0, r - hh + 1, x0 + w - 1, r) if up else box(x0, r, x0 + w - 1, r + hh - 1)
        g &= solid_depth > P[2] - 0.8
        if kind == 'door':
            T.put(g, 'uk_wood', 2.4)
            T.put(g & (XX == x0), 'uk_wood', 1.4)
        elif kind == 'lamp':
            T.put(g, 'uk_lamp', whole(6.4 - 1.2 * (YY == (r if up else r + hh - 1)) - 1.8 * ((XX == x0 + 1) & (w == 3)), 2))
        else:
            sunny = y > float(sun_line(P, h))
            T.put(g, 'uk_iron', 3.0 if sunny else 1.4)
        if kind != 'door' and hh > 1:
            lin = box(x0 - 1, r - hh, x0 + w, r - hh) if up else box(x0 - 1, r + hh, x0 + w, r + hh)
            T.lift(lin & T.isa('uk_honeystone'), 0.8)


# ---- frosted trees

def branches(seed, height, spread=0.5, levels=6, lean=0.0, first=0.22, ratio=0.78):
    """A bare tree as line pieces (x0, y0, x1, y1, thickness, level) in metres from its foot: a trunk that forks again and again, each fork uneven, twigs reaching up and out."""
    rng = np.random.default_rng(seed)
    out = []

    def grow(x, y, a, ln, th, lv):
        n = 3
        for i in range(n):
            a += rng.normal(0, 0.07) - 0.05 * np.sin(a) * (lv > 1)
            x1, y1 = x + np.sin(a) * ln / n, y + np.cos(a) * ln / n
            out.append((x, y, x1, y1, th * (1 - 0.1 * i), lv))
            x, y = x1, y1
            if 0 < lv < levels and rng.random() < 0.4:
                b = a + rng.choice([-1, 1]) * rng.uniform(0.5, 0.95)
                grow(x, y, b, ln * rng.uniform(0.45, 0.62), th * 0.5, lv + 2)
        if lv >= levels:
            return
        w = rng.uniform(0.75, 1.2, 2) * spread
        grow(x, y, a - w[0], ln * ratio * rng.uniform(0.85, 1.12), th * 0.68, lv + 1)
        grow(x, y, a + w[1], ln * ratio * rng.uniform(0.85, 1.12), th * 0.66, lv + 1)
        if lv < 2:
            grow(x, y, a + rng.uniform(-0.2, 0.2), ln * ratio, th * 0.6, lv + 1)

    grow(0.0, 0.0, lean, height * first, height * 0.035, 0)
    return out


def tree_cover(cam, segs, X, Z, foot=0.0, thin=0.0):
    """How much of each pixel the tree's wood and its twigs cover, 0..1 (two arrays), from an 8 x 8 grid inside each pixel; twigs are at least `thin` m thick, their frost with them."""
    k = 8
    wood, twig = np.zeros((N * k, N * k), bool), np.zeros((N * k, N * k), bool)
    for x0, y0, x1, y1, th, lv in segs:
        th = max(th, thin if lv > 2 else 0.0, 0.11 if lv in (2, 3) else 0.0)
        a = np.array([cam.col(X + x0, Z), cam.row(foot + y0, Z)])
        b = np.array([cam.col(X + x1, Z), cam.row(foot + y1, Z)])
        half = max(0.5, th * cam.per(Z) * k / 2)
        n = int(np.hypot(*(b - a)) * k) + 2
        g = wood if lv <= 3 else twig
        for u in np.linspace(0, 1, n):
            c = ((a + (b - a) * u) + 0.5) * k
            xa, xb, ya, yb = int(round(c[0] - half)), int(round(c[0] + half)), int(round(c[1] - half)), int(round(c[1] + half))
            if xb > 0 and yb > 0 and xa < N * k and ya < N * k:
                g[max(0, ya):max(0, yb), max(0, xa):max(0, xb)] = True
    f = lambda g: g.reshape(N, k, N, k).mean((1, 3))
    return f(wood), f(twig)


_TREES = {}


def tree(im, cam, spec, h):
    """Lay a frosted tree over the colours `im`: a dark trunk and limbs, white with rime along their upper sides, in a haze of white twigs; blue in shade and gold above the sun's line."""
    key = (cam.f, cam.h, cam.flip, spec['X'], spec['seed'])
    if key not in _TREES:
        _TREES[key] = tree_cover(cam, branches(spec['seed'], spec['height'], **spec.get('grow', {})), spec['X'], spec['Z'], spec.get('foot', 0.0), spec.get('thin', 0.02))
    wood, twig = _TREES[key]
    Y = cam.eye + (cam.h - YY) * spec['Z'] / cam.f
    if cam.flip is not None:
        Y = 2 * cam.flip - Y
    P = np.stack([np.full((N, N), spec['X']) + 0 * YY, Y, np.full((N, N), spec['Z'])], -1)
    warm = np.clip((Y - sun_line(P, h) - spec.get('late', 0.0) + 1.2 * (vn(XX / 2.5, YY / 2.5, 1.0, 41) - 0.5)) / 0.8 + 0.5, 0, 1)
    warm = whole(warm, 3)
    grain = vn(XX * 1.3, YY * 1.3, 1.0, spec['seed']) - 0.5
    rime = colours('uk_frost', whole(5.2 + 1.8 * grain, 2)) * (1 - warm[..., None]) + colours('uk_frost', whole(9.0 + 1.8 * grain, 2)) * warm[..., None]
    bark = colours('uk_bark', whole(2.8 + 2.6 * warm, 2))
    bark = bark * 0.7 + rime * 0.3 * (Y > 2.6)[..., None] + bark * 0.3 * (Y <= 2.6)[..., None]                 # rime on the limbs, none on the trunk
    a = whole(np.clip(2.2 * (twig - 0.16), 0, 0.94), 4)[..., None]
    im[:] = im * (1 - a) + rime * a
    b = whole(np.clip(1.5 * wood, 0, 1) * (0.55 + 0.45 * (wood > 0.45)), 4)[..., None]
    im[:] = im * (1 - b) + bark * b
    top = (wood > 0.3) & (shifted(wood > 0.3, 0, 1) == 0) & (Y > 2.2)
    im[top] = (0.25 * im + 0.75 * rime)[top]


# ---- smoke

def smoke(im, cam, X, Y, Z, spec, p, h):
    """Smoke going straight up from a chimney's mouth at (X, Y, Z): a thin column that widens, thins and fades as it climbs, its edges stirring slowly upward (whole turns a loop, so it
    joins); blue below, gold where it climbs into the sun."""
    x0, y0 = cam.col(X, Z), cam.row(Y, Z)
    sgn = -1 if cam.flip is None else 1
    up = (YY - y0) * sgn                                    # px above the mouth
    q = np.clip(up / spec['reach'], 0, 1)
    ph = 2 * np.pi * p / BEATS
    mid = x0 + spec.get('lean', 0.0) * q + 0.5 * q * np.sin(up / 4.2 - ph) + 0.35 * q * np.sin(up / 2.3 - 2 * ph + 1)
    wide = spec['w0'] + (spec['w1'] - spec['w0']) * q ** 0.8 + 0.35 * q * np.sin(up / 3.1 - 2 * ph + 2)
    a = np.clip((wide - np.abs(XX - mid)) / 0.9 + 0.5, 0, 1) * (up > -0.5) * (up < spec['reach']) * spec.get('strength', 0.85) * (1 - q) ** 0.7
    a = whole(a, 6)[..., None]
    gold = np.clip((up - spec['gold']) / 5.0, 0, 1)
    side = np.clip((XX - mid) / np.maximum(wide, 0.6), -1, 1)
    c = colours('uk_smoke', whole(3.6 + 4.6 * gold + 0.9 * side, 2))
    if spec.get('clip') is not None:
        a = a * (XX <= spec['clip'])[..., None]
    im[:] = im * (1 - a) + c * a


# ---- ducks: hand-drawn, swimming left; the last row is the waterline
# g the drake's green head, G its sheen, w the white neck ring, y bill, c chestnut breast, s pale grey flank, S its lit back, d dark stern, b brown, B lit brown, k eye

DUCKS = {
    'drake': ['.gG.....',
              'yggg....',
              '..wcSSSd',
              '..ccSSsd',
              '...cssd.'],
    'hen': ['.bB.....',
            'oBkb....',
            '..bBBBbb',
            '..BBbBb.',
            '...bbb..'],
    'drake_s': ['.gG...',
                'ygg..d',
                '.wcSSd',
                '..csd.'],
    'hen_s': ['.bB...',
              'oBb...',
              '.bBBbb',
              '..bBb.'],
}
DUCK_INK = dict(g=('uk_drake', 2.8), G=('uk_drake', 5.4), w=('uk_white', 7.6), y=('uk_bill', 6.6), o=('uk_bill', 4.4), c=('uk_duck', 2.8), s=('uk_sheep', 5.0), S=('uk_sheep', 6.8), d=('uk_duck', 0.8),
                b=('uk_duck', 2.6), B=('uk_duck', 5.4), k=('uk_duck', 0.6))


# ---- the plan of each version

COTTAGES = [
    # s0, s1, eave, ridge, and what stands on it; the row runs from the near left to the far right
    dict(s0=-4.6, s1=6.6, eave=3.5, ridge=7.6, sag=0.35, gables=[(-0.3, 2.9, 5.3, 0.2), (4.0, 4.4, 7.2, 0.5)], chimneys=[(3.0, 1.7, 0.95)]),
    dict(s0=6.6, s1=13.4, eave=2.9, ridge=5.8, t=-0.3, sag=0.34, gables=[(10.9, 3.0, 5.0, 0.2)], chimneys=[(8.0, 1.5, 0.9)]),
    dict(s0=13.4, s1=23.0, eave=3.7, ridge=7.7, t=0.3, sag=0.26, gables=[(17.4, 4.6, 7.2, 0.4)], chimneys=[(22.4, 1.4, 0.9)]),
    dict(s0=23.0, s1=33.0, eave=2.9, ridge=5.8, t=-0.2, sag=0.3, gables=[(28.6, 3.2, 5.0, 0.2)], chimneys=[(32.0, 1.6, 0.9)]),
]
OPENINGS_ART = [('lamp', 4.6, 1.0, 0.5, 3, 3), ('glass', 4.0, 4.0, 0.5, 2, 3), ('door', 6.0, 0.0, 0.0, 2, 6), ('glass', -0.3, 1.2, 0.2, 2, 3), ('glass', 1.6, 1.2, 0.0, 2, 2),
                ('glass', 8.2, 1.1, -0.3, 2, 2), ('door', 9.6, 0.0, -0.3, 1, 4), ('glass', 11.0, 3.1, -0.1, 1, 2), ('glass', 17.0, 1.1, 0.7, 2, 2), ('glass', 17.8, 4.0, 0.7, 1, 2),
                ('door', 20.6, 0.0, 0.3, 1, 3), ('glass', 28.0, 1.2, 0.0, 1, 1)]
WATER = -0.4
LOW_WALL = [(-6.0, 5.0, 0.3), (5.0, 34.0, 0.44)]

PLAN = {
    True: dict(cam=(56.0, 37, 1.45), row=((-9.4, 13.4), 47.0),
               sky=[(0, 2.2), (12, 3.4), (26, 5.8), (36, 8.0)],
               openings=OPENINGS_ART,
               bank=(14.4, 8.2, 2.0, 11.0), stream=3.6,
               trees=[dict(X=6.0, Z=15.0, height=11.5, seed=9, late=2.8)], tufts=[(55, 61, 0), (57, 51, 2)], fall=(44, 22, 47, 17, 30),
               smoke=[(0, dict(reach=26, w0=0.5, w1=2.2, gold=3)), (1, dict(reach=19, w0=0.4, w1=1.7, gold=3, strength=0.85))],
               ducks=[('drake', 34, 55, 2), ('hen', 45, 57, 2), ('drake_s', 21, 47, 0)]),
    False: dict(cam=(38.0, 44, 1.45), row=((-8.6, 13.6), 47.0),
                sky=[(0, 3.1), (5, 3.35), (24, 3.7), (34, 4.8), (43, 6.4)],
                openings=OPENINGS_ART,
                bank=(14.4, 8.2, 2.0, 11.0), stream=3.6,
                trees=[dict(X=11.2, Z=15.0, height=11.0, seed=9, late=2.2)], tufts=[], fall=(50, 36, 52, 17, 40), change={0: dict(chimneys=[(-0.2, 1.4, 0.95)])},
                smoke=[(0, dict(reach=24, w0=0.5, w1=1.6, gold=3, clip=9)), (3, dict(reach=9, w0=0.75, w1=1.1, gold=2, strength=1.0))],
                ducks=[('hen_s', 24, 54, 2), ('drake_s', 34, 57, 2), ('hen_s', 43, 59, 2)]),
}


def light_at(p):
    """The height of the sun's lower edge on the near corner: it creeps down the walls through the first half of the loop and gently back."""
    return 2.8 - 1.4 * (0.5 - 0.5 * np.cos(2 * np.pi * p / BEATS))


def solid(art):
    """The row of cottages and the low wall of one version. Returns (the Row, the Solid)."""
    P = PLAN[art]
    R = Row(*P['row'])
    W = Solid()
    for i, c in enumerate(COTTAGES):
        cottage(W, R, **{**c, **P.get('change', {}).get(i, {})})
    a = P['stream']
    for s0, s1, top in LOW_WALL:                          # the low dry-stone wall along the stream, frost on its cap
        ed = np.linspace(s0, s1, 9)
        hs = [top + 0.05 * np.sin(5.0 * s) for s in ed]
        for s, e, y0, y1 in zip(ed, ed[1:], hs, hs[1:]):
            W.face([R(s, WATER, a), R(e, WATER, a), R(e, y1, a), R(s, y0, a)], 'dry')
            W.face([R(s, y0, a), R(e, y1, a), R(e, y1, a - 0.55), R(s, y0, a - 0.55)], 'cap')
    return R, W


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def view(art, cam, p):
    """All that stands above the water, seen by a camera (the true one, or the mirrored one for the reflections), in colour."""
    P = PLAN[art]
    h = light_at(p)
    R, W = solid(art)
    T = Tones()
    rows = YY if cam.flip is None else 2 * cam.h - YY
    T.put(YY < N, 'uk_dawn', whole(sky_steps(P['sky'], rows), 4))
    # the far side of the valley: frosted woods, blue, rose where the light touches their heads
    sgn = 1 if cam.flip is None else -1
    crest = 3.2 + 2.0 * vn(XX / 9.0, 0 * XX, 1.0, 3) + 1.1 * vn(XX / 2.2, 0 * XX, 1.0, 4)
    hgt = (cam.h - YY) * sgn
    far = (hgt >= -1) & (hgt < crest)
    T.put(far, 'uk_frost', whole(2.8 + 0.9 * (vn(XX / 1.6, YY / 1.3, 1.0, 6) - 0.5) + 1.4 * (hgt > crest - 1.6), 4))
    ground(T, cam, R, P, h)
    on, depth = paint_solid(T, W, R, cam, h)
    openings(T, R, cam, P['openings'], h, np.where(on, depth, 1e9))
    im = np.zeros((N, N, 3))
    T.lay(im)
    for i, sp in P['smoke']:
        c = {**COTTAGES[i], **P.get('change', {}).get(i, {})}
        s, up, _ = c['chimneys'][0]
        q = R(s, 0, c.get('t', 0.0) - 2.7)
        smoke(im, cam, q[0], c['ridge'] + up, q[2], sp, p, h)
    return im, T


def ground(T, cam, R, P, h):
    """The lane, the bank and the meadow, all in blue frost shade."""
    if cam.flip is not None:
        return
    X, Z = cam.ground(0.0)
    s, t = R.plan(X, Z)
    g = YY > cam.h
    tuft = vn(s * 1.2, t * 2.0, 1.0, 21) - 0.5
    T.put(g, 'uk_frost', whole(4.0 + 1.2 * tuft, 4))
    T.put(g & (t < 2.6) & (t > -8), 'uk_frost', whole(3.2 + 0.8 * tuft, 4))


def shore(P, s):
    """How far out from the row the near bank's edge runs, at s along it: the stream bends in toward the cottages past the near one, round a tongue of water meadow."""
    a, b, s0, s1 = P['bank']
    return a + (b - a) * ease((s - s0) / (s1 - s0)) + 0.3 * np.sin(s * 0.9) + 0.18 * np.sin(s * 2.3 + 1)


# tussocks of sedge: straw blades leaning apart from one root (r, d the darker foot), rime on their tips (f)
SEDGE = [['....f...', '.r..r...', '.r..r.f.', '..r.rr..', '..rrr.r.', '..drdr..', '...ddd..'],
         ['...f..', '.r.r..', '.r.r.f', '..rrr.', '..ddd.'],
         ['.f...', '.r.r.', '..rr.', '..dd.']]


def meadow(T, cam, R, P, tufts):
    """The near bank: frosted grass in blue shade, paler drifts over it, a dark lip of wet earth along the water, and tussocks of straw-coloured sedge with rime on their heads. Returns its mask."""
    X, Z = cam.ground(-0.12)
    s, t = R.plan(X, Z)
    on = (YY > cam.h + 1) & (t >= shore(P, s))
    drift = vn(s * 0.9, t * 1.6, 1.0, 51) - 0.5
    blade = vn(XX / 1.4, YY / 0.9, 1.0, 52) - 0.5
    T.put(on, 'uk_frost', whole(2.7 + 1.5 * drift + 0.7 * blade, 4))
    T.put(on & (drift < -0.26), 'uk_grass', whole(3.2 + 1.0 * blade, 2))
    T.put(on & (drift > 0.27), 'uk_frost', whole(5.0 + 0.8 * blade, 4))
    off = ~on & (YY > cam.h + 1)
    T.put(on & (shifted(off, 1, 0) | shifted(off, 0, 1)), 'uk_frost', whole(4.4 + blade, 4))      # the turf's edge, one pixel of frost over the water
    for x, y, k in tufts:
        T.sprite(SEDGE[k], x, y, dict(f=('uk_frost', 6.4), r=('uk_reed', 4.6), d=('uk_reed', 2.4)))
    return on


def shifted3(a, dy):
    """A picture's rows moved dy down, its edge rows kept."""
    return a[np.clip(np.arange(N) - dy, 0, N - 1)]


def ripples(im, wet, x, foot, w, reach=5):
    """What a swimming duck does to the water: a dim mirror of dark water right under it, a bright line at its breast and two short arms of a wake spreading behind it."""
    light = colours('uk_foam', np.array(5.4))
    dark = colours('uk_stream', np.array(1.2))

    def dab(c, r, col, a):
        c, r = int(round(c)), int(round(r))
        if 0 <= c < N and 0 <= r < N and wet[r, c]:
            im[r, c] = im[r, c] * (1 - a) + col * a

    for i in range(1, w - 1):
        dab(x + i, foot + 1, dark, 0.55)
    dab(x, foot, light, 0.6)
    dab(x - 1, foot + 1, light, 0.35)
    for i in range(reach):
        dab(x + w - 1 + i, foot + 1 + i // 3, light, 0.55 * (1 - i / reach))
        if i > 1:
            dab(x + w - 1 + i, foot - 1 - i // 4, light, 0.35 * (1 - i / reach))


_SOLID = {}


def solid_mask(art, cam):
    """The pixels where the cottages and their wall stand."""
    if art not in _SOLID:
        _SOLID[art] = solid(art)[1].see(cam)[0] >= 0
    return _SOLID[art]


def falling_frost(im, spec, p):
    """Once a loop a twig lets go its frost: a few bright grains drift straight down in their own columns, gold while they are in the sun and pale blue below it, thinning as they fall."""
    x0, y0, y1, start, turn = spec
    for i, (dx, late, sp) in enumerate(((0, 0, 1.7), (2, 1, 1.5), (-2, 1, 1.9), (1, 3, 1.6), (4, 2, 1.4), (-3, 4, 1.5), (3, 5, 1.8), (-1, 6, 1.5), (5, 5, 1.7))):
        q = p - start - late
        if q < 0:
            continue
        y = int(round(y0 + (i * 2) % 3 + sp * q))
        if y > y1 - (i % 3) * 2:
            continue
        for k, a in ((0, 0.95), (1, 0.45)):                # a grain and its short bright tail
            r = y - k
            if y0 <= r < N and 0 <= x0 + dx < N:
                c = colours('uk_frost', np.array(9.6 if r < turn else 6.4))
                im[r, x0 + dx] = im[r, x0 + dx] * (1 - a) + c * a


def scene(art, p=0):
    P = PLAN[art]
    cam = Camera(P['cam'][0], P['cam'][1], eye=P['cam'][2])
    R = Row(*P['row'])
    im, T = view(art, cam, p)
    ref, _ = view(art, cam.mirrored(WATER), p)
    X, Z = cam.ground(WATER)
    s, t = R.plan(X, Z)
    wet = (YY > cam.h) & (t > P['stream']) & (t < shore(P, s))
    out = im.copy()
    ph = 2 * np.pi * p / BEATS
    depth = np.clip((YY - cam.h) / (N - cam.h), 0, 1)
    pair = np.floor((YY - cam.h) / 2)                       # rows slide in pairs, each pair at its own moment
    slide = np.round((0.45 + 0.8 * depth) * np.sin(ph + 2 * np.pi * _hash(pair, 0 * pair, 7))).astype(int)
    sx = np.clip(XX.astype(int) + slide, 0, N - 1)
    soft = 0.25 * shifted3(ref, -1) + 0.5 * ref + 0.25 * shifted3(ref, 1)       # still water draws a reflection out a little, up and down
    r2 = soft[YY.astype(int), sx]
    weed = vn(s * 0.28, t * 2.3, 1.0, 33)                   # water weed trailing down the stream under the clear water
    base = colours('uk_stream', whole(2.4 + 0.8 * (1 - depth) + 0.6 * (weed - 0.5) - 1.2 * (weed > 0.66), 4))
    # the stream gives back most of what stands over it, darker and cooler; warm light stays bronze rather than turning khaki
    warm = np.clip((r2[..., 0] - r2[..., 2]) / 110.0, 0, 1)
    k = 0.40 + 0.16 * depth
    cool = r2 * (1 - k[..., None]) + base * k[..., None]
    bronze = r2 * np.array([0.74, 0.72, 0.74]) + np.array([6.0, 6.0, 20.0])
    water = cool * (1 - warm[..., None]) + bronze * warm[..., None]
    out[wet] = water[wet]
    G = Tones()
    meadow(G, cam, R, P, P['tufts'])
    on = G.step >= 0
    gc = np.zeros((N, N, 3))
    G.lay(gc)
    behind = np.where(solid_mask(art, cam), False, on)
    out[behind] = gc[behind]
    wet &= ~behind
    lee = wet & shifted(on, -1, 0)                         # dark water under the turf's edge
    out[lee] = 0.6 * out[lee] + 0.4 * colours('uk_stream', np.array(0.6))
    for t_ in P['trees']:
        tree(out, cam, t_, light_at(p))
    falling_frost(out, P['fall'], p)
    # ducks
    D = Tones()
    for name, x0, foot, v in P['ducks']:
        x = (x0 - v * p + 10) % 64 - 10 if v else x0 + int(round(1.2 * np.sin(ph)))
        D.sprite(DUCKS[name], x, foot, DUCK_INK)
        ripples(out, wet, x, foot, len(DUCKS[name][0]), reach=6 if v else 3)
    on = D.step >= 0
    dc = np.zeros((N, N, 3))
    D.lay(dc)
    out[on & wet] = dc[on & wet]
    return out


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'stream')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('uk_dawn', i / 10))) for t in TEXT for i in range(33, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('uk_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 49)) >= 4.55
    skies = {'cotswold sunrise': [(y, pk.shade('uk_dawn', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
