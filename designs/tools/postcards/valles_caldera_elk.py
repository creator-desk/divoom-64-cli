"""valles-caldera-elk: The Great Caldera. Elk graze a vast gold grass valley inside an old volcano at Valles Caldera, New Mexico, on an early autumn morning, mist in the low ground,
dark spruce domes round it and a small log cabin at the forest's edge; on a 64x64 LED panel.

The picture. An early autumn morning in the Valle Grande, the broad round grass floor of the Valles Caldera, seen from a low rise at its edge and looking across it. The floor is flat and huge:
gold-tan and pale green grass in long drifts, with a creek winding through it in tight loops, from a wide bend near us out into the distance. Low mist lies in the hollows along the far
floor and the creek and at the foot of the forest. Round the far side stands the rim: rounded volcanic domes under dark green spruce and fir, a few gold aspen patches on their flanks, the
farthest dome blue in the morning haze, under a soft blue sky. The sun is low in the east, on the left, so the domes' left flanks and the elk's backs take its light. A small log cabin
stands at the forest's edge on the left. A loose herd of elk grazes on the near floor: cows and calves at unlike distances, facing both ways, some overlapping, tan-brown with dark brown
necks and pale rump patches; one bull with branching antlers stands among them.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). Frame 0: the bull stands with his head raised, antlers clear against the pale far floor. He holds it,
lowers his head to graze, grazes a while, and lifts it again over three poses and holds it into the join. A cow near him looks up while his head is down and grazes again. The mist thins slowly
over the loop and gathers back, a step at a time on the beat, never blinking.

The face. The clock and date sit in the soft blue sky; the domes rise above row 28 only at the panel's sides, and nothing moves above row 28, so nothing beside the clock changes.

Scale (an elk is 1.5 m at the shoulder; a cow 1.4 m and a calf 1.0 m here, the antlers to 1.2 m above the bull's head). One pinhole camera per version, the eye 4.5 m above the floor (a low
rise at its edge), looking level. Art: f = 80 px a metre at 1 m, horizon on row 31; the bull 17 m away (4.7 px a metre: 7 rows to the shoulder, the antlers 6 rows over the head), cows
at 19-28 m (6 to 4 rows), a calf at 20 m (4 rows), each on its distance's foot row; the cabin about 80 m away (6 px wide). Face: f = 64, horizon on row 40; the bull 16 m away (6 rows to
the shoulder), cows 18-22 m (5 and 4 rows), a calf 21 m (3 rows).

Ramps: the series' nm_* (see "Set by the opener of New Mexico" in the brief), and nm_valles_meadow (pale green grass), nm_valles_spruce (spruce and fir on the domes), nm_valles_far (the far dome
in the morning haze), nm_valles_aspen (aspen gold in haze), nm_valles_creek (the creek with the sky in it), nm_valles_elk (grey-buff elk, chocolate neck, pale rump) and nm_valles_antler (antler, brown beam to ivory tips);
the mist mixes toward two fixed colours, cream where the sun lies on it and a cooler grey-blue below.
Helpers: `dome` (a rounded forested dome from its measures, lit on its east flank, spruce tips along its skyline, aspen drifts), `valle` (the grass floor in perspective, drifts of gold and
green, tufts near), `creek` (a winding creek traced on the ground), `mist` (a veil in fixed levels lying in the low ground), `ELK` sprites (cow, calf and bull in sizes, grazing and head up),
`herd` (with each elk's short shadow laid away from the sun), `cabin`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'valles-caldera-elk'
FRAMES, SPEED = 48, 200
META = {"title": "The Great Caldera", "category": "nature",
        "description": "Elk graze the vast gold grass valley of the Valles Caldera in New Mexico on an autumn morning, mist in the low ground, dark spruce domes all round and a bull lifting his head. "
                       "#newmexico #elk #pixelart"}
# the series' text pairs: dark for pale turquoise skies, light for dusk, lamplight and night
TEXT = ('#0B1640', '#4E1430')
TEXT_LIGHT = ('#FFF6EC', '#FFD08A')

pk.register_ramps({
    # ---- skies
    # turquoise day sky: deep cobalt (0-2), turquoise blue (3-5), pale turquoise (6-8), warm haze (9-10)
    'nm_day': pk.make_ramp(['#123C8C', '#1E64B0', '#2E92C8', '#62BED8', '#A8DEE4', '#EEF4E6']),
    # high-desert blue, deeper and clearer at altitude: ink blue (0-2), cobalt (3-5), blue (6-8), pale (9-10)
    'nm_desert_blue': pk.make_ramp(['#0C1A5C', '#14308A', '#2250B4', '#3E78D0', '#7EA8E2', '#D4E4F4']),
    # sunset: violet (0-2), rose (3-5), coral (6-8), gold (9-10)
    'nm_sunset': pk.make_ramp(['#2A1E5E', '#5E3478', '#B44E7A', '#EE7A5A', '#FFB45A', '#FFE6A0']),
    # deep violet dusk to turquoise: indigo violet (0-2), violet blue (3-5), steel blue (6-7), turquoise (8-10)
    'nm_dusk': pk.make_ramp(['#140E34', '#2A1E5C', '#3E3C86', '#3C6C9E', '#4EA2AE', '#A6DCCC']),
    # clear cold night: ink (0-2), night violet blue (3-5), stars (8-10)
    'nm_night': pk.make_ramp(['#06061A', '#0E0E30', '#1C1C4C', '#363A72', '#8088BA', '#F2F0FF']),
    # far ranges: dark violet silhouette (0-2), mauve (3-6), pale haze (7-10)
    'nm_haze': pk.make_ramp(['#161430', '#2C2450', '#4E3E6E', '#7E6A8E', '#B8A6B6', '#ECE0E0']),
    # lamplight and lit windows: dim (0-3), amber (4-6), bright (7-10)
    'nm_lamp': pk.make_ramp(['#3A1C20', '#8A4220', '#D8862A', '#FFC04A', '#FFE498', '#FFFBE6']),
    # cavern dark: rock out of the lamps' reach (0-4), warm limestone where they fall (5-10)
    'nm_cavern': pk.make_ramp(['#0C0A12', '#1E1820', '#3A2E30', '#5E4A42', '#8C7058', '#C8A47E']),
    # ---- adobe, earth and shade
    # adobe pink: violet shade (0-2), rose brown (3-5), adobe pink in sun (6-8), pale (9-10)
    'nm_adobe': pk.make_ramp(['#2E1E36', '#5A3442', '#8E5450', '#C47E68', '#E6AA8A', '#F8DCC4']),
    # tan earth, dirt and sand: violet shade (0-2), brown (3-5), tan in sun (6-8), dust (9-10)
    'nm_tan': pk.make_ramp(['#2A2236', '#56404A', '#8A6A5A', '#B8946E', '#DCBE92', '#F6E6C8']),
    # cool shadow laid over sunlit walls and sand: deep violet (0-2), violet blue (3-6), lilac (7-10)
    'nm_shade': pk.make_ramp(['#141230', '#262250', '#3E386E', '#5E5688', '#8A7EA6', '#BDB0C8']),
    # ---- plants
    # cottonwood gold: olive shade (0-2), ochre (3-4), gold (5-7), lemon lit (8-10)
    'nm_cottonwood': pk.make_ramp(['#2E2620', '#6A5020', '#B88A18', '#ECBE24', '#FFE070', '#FFF6C8']),
    # juniper and pinon, dark blue green
    'nm_juniper': pk.make_ramp(['#0C1618', '#16282A', '#24403A', '#3A5C48', '#62845E', '#A8BE94']),
    # sagebrush and chamisa leaves, grey green
    'nm_sage': pk.make_ramp(['#1E2430', '#3A4648', '#5E6E62', '#86967E', '#B2BEA0', '#E0E6CC']),
    # yucca leaves (0-7) and its cream flower stalk (8-10)
    'nm_yucca': pk.make_ramp(['#14201E', '#24402E', '#3E6438', '#6A8A44', '#A8B86A', '#E8EAB8']),
    # grass gold and a field at dusk: blue violet shade (0-2), olive brown (3-4), gold (5-7), straw (8-10)
    'nm_grass': pk.make_ramp(['#1A1A30', '#3A3436', '#6E5E3A', '#A88E48', '#D6BC6E', '#F4E6B0']),
    # ---- rock
    # gypsum white: blue lilac shade (0-3), lilac white (4-6), white (7-10)
    'nm_gypsum': pk.make_ramp(['#3A4074', '#6C74A6', '#A6AACC', '#D6D8E8', '#F4F2F0', '#FFFFFF']),
    # red rock bands: wine shade (0-2), brick (3-5), red orange lit (6-8), pale (9-10)
    'nm_red_rock': pk.make_ramp(['#2A1222', '#5E1E26', '#963428', '#C85A36', '#E8906A', '#F8C8A8']),
    # ochre and cream bands
    'nm_ochre': pk.make_ramp(['#2E2226', '#644630', '#A47A3A', '#D4AA52', '#EED08A', '#FAF0D0']),
    # grey granite
    'nm_granite': pk.make_ramp(['#1A1C2C', '#383C50', '#62667A', '#9094A2', '#C0C2C8', '#EEEEEA']),
    # pink granite, watermelon at sunset
    'nm_granite_pink': pk.make_ramp(['#2A1A2C', '#56303E', '#8C5258', '#C07E7C', '#E4AEA6', '#F8DED6']),
    # black basalt of the gorge's rim
    'nm_basalt': pk.make_ramp(['#0A0A12', '#18181F', '#2A2A32', '#44424A', '#6E6A70', '#A8A2A2']),
    # ---- water
    # the Rio Grande: deep teal (0-2), green teal (3-5), sky in the water (6-8), foam (9-10)
    'nm_river': pk.make_ramp(['#0A1820', '#14303A', '#20505A', '#3A7680', '#7AAAB0', '#D4E8E4']),
    # ---- chile and paint
    'nm_red_chile': pk.make_ramp(['#2A0A1A', '#600E22', '#A01826', '#D42C24', '#F46A44', '#FFC4A0']),
    'nm_green_chile': pk.make_ramp(['#0E1E14', '#1C3A1C', '#2E5E22', '#4E8A2C', '#8EBC56', '#DCEEA8']),
    # turquoise paint on doors and window frames
    'nm_turquoise': pk.make_ramp(['#0E2A3A', '#145A66', '#1E8C8E', '#3CBCB0', '#8EE2D2', '#E6FAF2']),
    # ---- balloons: the burner's flame, and fabric dim at dusk (0-3) and lit from inside (5-10)
    'nm_flame': pk.make_ramp(['#3A0E1E', '#8A2A14', '#E0641A', '#FFA830', '#FFE07A', '#FFFCE8']),
    'nm_fabric_red': pk.make_ramp(['#1C0C26', '#481834', '#902434', '#E04A30', '#FF9A4C', '#FFE6A6']),
    'nm_fabric_gold': pk.make_ramp(['#241A2E', '#5A3E36', '#A87A2A', '#F2B828', '#FFE068', '#FFF8D0']),
    'nm_fabric_orange': pk.make_ramp(['#221228', '#5C2A30', '#B0501E', '#F68420', '#FFBC58', '#FFEDB8']),
    'nm_fabric_blue': pk.make_ramp(['#0C0E30', '#1A2460', '#2E4C9A', '#4A84D0', '#96C2EE', '#EEF6FF']),
    'nm_fabric_teal': pk.make_ramp(['#0A1A28', '#143E4C', '#1E7478', '#36AC9C', '#86DCC0', '#E8FAE6']),
    'nm_fabric_purple': pk.make_ramp(['#140C2C', '#2E1A52', '#5C2C86', '#9A4CB4', '#D492D8', '#FAE2F4']),
    'nm_fabric_green': pk.make_ramp(['#0C1A1E', '#1A3C2A', '#2E6A30', '#5AA43A', '#AAD866', '#F0FAC8']),
    'nm_fabric_white': pk.make_ramp(['#1E1C34', '#4A465E', '#868092', '#C8BEB6', '#F4E6CE', '#FFFCF0']),
    # wicker baskets and woven things
    'nm_wicker': pk.make_ramp(['#1A1218', '#3A2624', '#664430', '#966A44', '#C49C6C', '#EED4AC']),
    # ---- animals
    'nm_horse_grey': pk.make_ramp(['#1A1A26', '#3A3A48', '#62606E', '#908C96', '#C2BEC2', '#F0EEEA']),
    'nm_roadrunner': pk.make_ramp(['#1A1418', '#3C2C28', '#6A5040', '#9A7A5E', '#C8AC8C', '#F2E6D2']),
    'nm_elk': pk.make_ramp(['#1E1218', '#46281E', '#7A4628', '#A86E3E', '#D0A070', '#F0D8B4']),
    'nm_pronghorn': pk.make_ramp(['#2A1A1A', '#5E3A24', '#9C6630', '#CC9248', '#EAC48A', '#FAF2E4']),
    'nm_bighorn': pk.make_ramp(['#1E1A20', '#423832', '#6E5E4E', '#9A8870', '#C6B69C', '#EEE6D8']),
    # ---- people: skin, hair, cloth, steel
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'nm_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'nm_hair': pk.make_ramp(['#140C16', '#2E1C22', '#583428', '#8A5A38', '#C08E5A', '#EED4A6']),
    'nm_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'nm_cloth_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'nm_cloth_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'nm_cloth_green': pk.make_ramp(['#0E2A30', '#14503E', '#1E7A4A', '#46A85A', '#94D28A', '#E4F6D6']),
    'nm_cloth_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'nm_cloth_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'nm_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
})
FINE = ('nm_day', 'nm_desert_blue', 'nm_sunset', 'nm_dusk', 'nm_night', 'nm_haze', 'nm_river', 'nm_grass')      # ramps laid in quarter steps; the others in half steps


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
    """Round tones to whole steps, so that shapes stay crisp."""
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
        out.__dict__.update(self.__dict__)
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
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. keep: a mask of pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = [(y, x) for y, x in zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))) if keep is None or not keep[y + 1, x]]
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, float(i)) for i, ch in enumerate('jklmnopqrs')}, **more)


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- sky, stars and the far range

def sky(T, stops, ramp='nm_dusk', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / r) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def stars(T, spots, ramp='nm_night'):
    """Steady stars at hand-laid spots (x, row, step): single pixels, never in a line of three, never behind the clock."""
    for x, y, st in spots:
        T.dot(x, y, ramp, st)


def ridge(T, line, foot, step=1.2, base_lift=0.8, ramp='nm_haze', spurs=(), seed=3):
    """A far range's silhouette from a skyline of (x, row) points down to row `foot`, roughened a little along the crest; it lifts toward the haze at its foot. spurs: (x, row, length, slope)
    slanting ridges a quarter step lighter, so the face is not a flat cut-out."""
    top = curve(line, XX) + 0.7 * (vn(XX / 1.6, 0 * XX, 1.0, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    lift = base_lift * np.clip((YY - top) / max(1.0, foot - float(np.min(top))), 0, 1)
    T.put(on, ramp, whole(step + lift, 4))
    for x0, y0, length, slope in spurs:
        for i in range(int(length)):
            x, y = x0 + i, y0 + i * slope
            if 0 <= int(round(x)) < N and 0 <= int(round(y)) < N and on[int(round(y)), int(round(x))]:
                T.dot(x, y, ramp, step + 0.5 + lift[int(round(y)), int(round(x))])
    return on


# ---- the camera: a pinhole at the eye, looking level; ground at height 0

class Camera:
    """f: px a metre at 1 m; the horizon on row `horizon`; the eye `eye` m above the grass; the axis on column cx."""

    def __init__(self, f, horizon, eye=1.7, cx=31.5):
        self.f, self.h, self.eye, self.cx = f, horizon, eye, cx

    def row(self, y, z):
        return self.h - self.f * (y - self.eye) / z

    def col(self, x, z):
        return self.cx + self.f * x / z

    def ground(self):
        """Each pixel's place on the grass (x, z) in metres; z is inf at and above the horizon."""
        dy = YY + 0.5 - self.h
        z = np.where(dy > 0, self.f * self.eye / np.maximum(dy, 1e-6), np.inf)
        x = (XX - self.cx) * np.where(np.isfinite(z), z, 0) / self.f
        return x, z


# ---- this design's own ramps
pk.register_ramps({
    # pale green grass of the valle: blue-green shade (0-2), olive green (3-5), pale sage green (6-8), straw green (9-10)
    'nm_valles_meadow': pk.make_ramp(['#1C2A2C', '#384A36', '#62764A', '#92A466', '#C2CC92', '#EEF0CE']),
    # spruce and fir on the domes: near black green (0-2), spruce green (3-5), lit needles (6-8), pale (9-10)
    'nm_valles_spruce': pk.make_ramp(['#0C1A1E', '#15302C', '#21483C', '#33604A', '#5A8664', '#A2C09A']),
    # the far dome in the morning haze: blue-green shade (0-3), haze green (4-6), pale haze (7-10)
    'nm_valles_far': pk.make_ramp(['#22384C', '#36546A', '#4E707E', '#729490', '#A4BEB6', '#DAE8E2']),
    # aspen gold seen through haze
    'nm_valles_aspen': pk.make_ramp(['#3A463E', '#646644', '#908652', '#B8A862', '#D8C890', '#F0E8CA']),
    # the creek with the morning sky in it: deep shade (0-2), blue (3-5), sky (6-8), glare (9-10)
    'nm_valles_creek': pk.make_ramp(['#142836', '#22465C', '#386A88', '#5A92B2', '#92C0D8', '#DCF0F4']),
    # elk: dark chocolate neck (1-2), brown (3-4), grey-buff body (5-7), the pale rump patch (8-10)
    'nm_valles_elk': pk.make_ramp(['#1C1216', '#3C2620', '#62432E', '#8C6C50', '#B49A7A', '#EADDC2']),
    # antler: dark beam (0-3), brown (4-6), ivory tips (7-10)
    'nm_valles_antler': pk.make_ramp(['#20161A', '#3E2C28', '#66503E', '#94806A', '#CAB89C', '#F4EEDC']),
})
FINE = FINE + ('nm_valles_meadow', 'nm_valles_far', 'nm_valles_creek')
MIST_LIT, MIST_COOL = np.array(rgb('#F2EEE4'), float), np.array(rgb('#C6D0DA'), float)


# ---- the rim: rounded forested domes

def dome(T, cx, top, hw, foot, ramp='nm_valles_spruce', lit=4.6, shade=2.2, tips=0.0, aspen=3.6, stands=(), aspen_ramp='nm_cottonwood', seed=0, low=0.0, rag=1.0, shoulder=None, tuft=False, bumps=0.0, round_=0.7):
    """A rounded volcanic dome under forest, from its middle column cx, its top row, its half-widths (left, right) and its foot row: the skyline (1 - u^2)^0.7 of a broad hump. Lit on its
    east (left) flank by the low sun, shaded on the west; the forest's texture is upright streaks of crowns (tuft: small round irregular tufts instead, for a far dome in haze, so
    that it has no stripes), a little darker toward the foot. tips: the share of skyline columns where a spruce
    tip stands one or two pixels over it (never two side by side); rag: how far the forest's lower edge wanders. stands: (x, row, half-width, half-height) hand-placed aspen stands, gold
    at step `aspen`.
    low: haze lifted toward the foot. Returns the mask."""
    hl, hr = hw
    u = np.where(XX + 0.5 < cx, (XX + 0.5 - cx) / hl, (XX + 0.5 - cx) / hr)
    s = np.clip(1 - u * u, 0, 1) ** round_
    sky_row = foot - (foot - top) * s
    if shoulder:
        sx, sh, sw = shoulder
        sky_row = np.minimum(sky_row, sky_row - sh * np.exp(-((XX + 0.5 - sx) / sw) ** 2))
    if bumps:
        # a skyline of small irregular tree tufts: the edge raised and lowered by fine noise
        sky_row = sky_row - bumps * (vn(XX / 1.7, 0 * XX, 1.0, seed + 11) - 0.35) * 2 * np.clip(1 - u * u, 0, 1) ** 0.3
    on = (np.abs(u) < 1) & (YY + 0.5 >= sky_row) & (YY <= foot + rag * (vn(XX / 2.5, 0 * XX, 1.0, seed + 9) - 0.5) * 2.4)
    if tips > 0:
        col = np.arange(N)
        pick = _hash(col, 0 * col, seed + 7) < tips
        pick &= ~np.roll(pick, 1)
        tall = _hash(col, 0 * col + 3, seed + 8) < 0.35
        for x in col[pick]:
            r = int(np.floor(sky_row[0, x] + 0.5)) - 1
            if 0 <= r < N and abs(u[0, x]) < 0.97:
                on[r, x] = True
                if tall[x] and r > 0:
                    on[r - 1, x] = True
    sun = ease(0.5 - 0.55 * u)
    depth = np.clip((YY - sky_row) / max(1.0, foot - top), 0, 1)
    if tuft:
        crowns = 0.6 * (vn(XX / 1.3, YY / 1.3, 1.0, seed) - 0.5) + 0.4 * (vn(XX / 3.5, YY / 3.5, 1.0, seed + 1) - 0.5)
        tone = shade + (lit - shade) * sun - 0.6 * depth + 1.1 * crowns + low * depth
    else:
        crowns = 0.7 * (vn(XX / 1.0, YY / 2.2, 1.0, seed) - 0.5) + 0.3 * (vn(XX / 3.0, YY / 3.0, 1.0, seed + 1) - 0.5)
        tone = shade + (lit - shade) * sun - 0.6 * depth + 2.2 * crowns + low * depth
    T.put(on, ramp, whole(tone, 4 if ramp in FINE else 2))
    for k, (x0, y0, rx, ry) in enumerate(stands):
        # a grove of aspen: small gold tufts of unlike size scattered over the stand's area, thinning toward its edge so that they mix into the spruce, each lit at its upper left and
        # shaded at its lower right; a pale trunk pixel under a few of them
        for j in range(int(5 + 3.0 * rx * ry)):
            h1, h2, h3 = (float(_hash(k * 31 + j, q, seed + int(x0))) for q in (1, 2, 3))
            ang, rad = 2 * np.pi * h1, np.sqrt(h2)
            tx, ty = x0 + rx * rad * np.cos(ang), y0 + ry * rad * np.sin(ang)
            tr = 0.4 + 0.6 * h3 * (1 - 0.5 * rad)
            d = np.hypot(XX + 0.5 - tx, (YY + 0.5 - ty) * 1.15)
            blob = on & (d < tr + 0.2) & (YY + 0.5 > sky_row + 1.0) & ((crowns > -0.12) | (rad < 0.6))
            side = np.clip((XX + 0.5 - tx) + (YY + 0.5 - ty), -1, 1)
            T.put(blob, aspen_ramp, whole(aspen + 0.6 + 0.6 * sun - 0.8 * side - 1.8 * rad + 0.4 * (h3 - 0.5), 2))
            if h3 > 0.85 and rad > 0.75 and ty > y0:
                # a pale trunk showing under a tuft at the grove's lower edge, touching it
                bx, by = int(np.floor(tx)), int(np.floor(ty + tr + 0.2))
                if 0 <= bx < N and 0 <= by < N and on[by, bx] and blob[by - 1, bx]:
                    T.dot(bx, by, 'nm_ochre', 6.5)
    return on


# ---- the floor

def _catmull(pts, n=12):
    """A smooth curve through points (Catmull-Rom), n samples a span."""
    out = []
    P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = (np.array(P[j], float) for j in (i - 1, i, i + 1, i + 2))
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(P[-2], float))
    return np.array(out)


def creek_line(cam, pts):
    """The creek's middle line: pts as (column, row) on the panel turned into metres on the ground and smoothed; and each pixel's distance from it on the ground in metres."""
    gx, gz = cam.ground()
    zz = np.where(np.isfinite(gz), gz, 1e5)
    ground = []
    for x, r in pts:
        z = cam.f * cam.eye / (r - cam.h)
        ground.append(((x - cam.cx) * z / cam.f, z))
    line = _catmull(ground)
    d = np.full((N, N), 1e9)
    for (x0, z0), (x1, z1) in zip(line, line[1:]):
        vx, vz = x1 - x0, z1 - z0
        t = np.clip(((gx - x0) * vx + (zz - z0) * vz) / (vx * vx + vz * vz + 1e-9), 0, 1)
        d = np.minimum(d, np.hypot(gx - x0 - t * vx, zz - z0 - t * vz))
    return line, d


def valle(T, cam, wet, seed=11):
    """The valle's grass floor from the horizon down, in perspective: gold-tan grass, mottled in soft drifts that lie along the floor, paler and smoother far off in the haze, with upright
    blades near us; greener sedge in the wet ground along the creek (wet: each pixel's distance from it in metres) and in a few long swales. Returns the mask."""
    gx, gz = cam.ground()
    on = np.isfinite(gz)
    zz = np.where(on, gz, 1e5)
    far = np.clip(np.log(zz / 14.0) / np.log(60.0), 0, 1)
    lz = np.log(zz)
    swath = vn(gx / (2.2 + 0.1 * zz), lz * 5.0, 1.0, seed + 1) - 0.5
    near = np.clip(16.0 / zz, 0, 1.4)
    grain = vn(gx / 0.35, zz / 0.30, 1.0, seed + 2) - 0.5
    gold = 5.4 + 1.9 * far + 0.7 * swath + 0.4 * near * grain
    blade = vn(XX / 0.7 + 1.7, YY / 2.2, 1.0, seed + 3) - 0.5
    gold = gold + np.clip(near - 0.6, 0, 1) * 1.6 * blade
    edge = vn(gx / (1.2 + 0.06 * zz), lz * 8.0, 1.0, seed + 5) - 0.5
    swale = vn(gx / (9.0 + 0.3 * zz), lz * 2.4, 1.0, seed) > 0.7
    green = (wet < 1.8 + 3.0 * edge + 2.0 * far) | (swale & (edge > -0.25))
    T.put(on & ~green, 'nm_grass', whole(gold, 4))
    T.put(on & green, 'nm_valles_meadow', whole(gold - 0.3, 4))
    return on


def creek(T, cam, line, d, width=1.2, seed=13):
    """The creek winding over the floor along `line`, one width on the ground, so its loops narrow and close up with distance; where it is thinner than a pixel it is one unbroken thread
    along the projected line. The sky lies in it, paler far off; its top row a little darker under the far bank, and the bank's cut edge dark. Returns the water's mask."""
    gx, gz = cam.ground()
    ok = np.isfinite(gz)
    zz = np.where(ok, gz, 1e5)
    water = ok & (d < width / 2) & (zz < 400)
    sx = cam.cx + cam.f * line[:, 0] / line[:, 1]
    sy = cam.h + cam.f * cam.eye / line[:, 1]
    for (xa, ya), (xb, yb) in zip(zip(sx, sy), zip(sx[1:], sy[1:])):
        n = int(max(abs(xb - xa), abs(yb - ya)) * 2) + 1
        for q in np.linspace(0, 1, n + 1):
            x, y = int(np.floor(xa + (xb - xa) * q)), int(np.floor(ya + (yb - ya) * q))
            if 0 <= x < N and cam.h < y < N:
                water[y, x] = True
    far = np.clip(np.log(zz / 12.0) / np.log(30.0), 0, 1)
    tone = 6.2 + 1.4 * far + 0.6 * (vn(gx / 0.8, zz / 0.6, 1.0, seed) - 0.5)
    T.put(water, 'nm_valles_creek', whole(tone, 4))
    bank_up = water & ~np.roll(water, 1, 0)
    bank = np.roll(bank_up, -1, 0) & ~water & ok
    T.put(bank_up & (zz < 120), 'nm_valles_creek', whole(tone - 2.0, 4))
    T.put(bank & (zz < 60), 'nm_valles_meadow', 2.4)
    return water


# ---- the mist: a veil lying in the low ground, in fixed levels

def mist_alpha(bands, p, thin=0.42, seed=17):
    """The mist's cover at pose p: bands (row where it lies on the ground, rows it reaches up, rows it reaches down, strength, x from, x to): densest where it lies, its top soft and lumpy,
    broken by slow noise that sways a few pixels to and fro along the floor; it thins by `thin` toward the middle of the loop and gathers back, so that frame 0 shows the mist at its
    fullest. Cover in eighths, so that a pixel steps cleanly."""
    a = np.zeros((N, N))
    ph = 2 * np.pi * p / BEATS
    sway = 3.0 * np.sin(ph)
    for row, up, down, strength, x0, x1 in bands:
        reach = up * (0.75 + 0.8 * (vn((XX - 0.5 * sway) / 6.0, 0 * XX, 1.0, seed + 5) - 0.5))
        y = YY + 0.5
        across = np.where(y < row, np.exp(-((row - y) / np.maximum(reach, 0.5)) ** 2 * 1.6), np.exp(-((y - row) / down) ** 2 * 1.6))
        ends = ease((XX - x0) / 6.0) * ease((x1 - XX) / 6.0)
        breaks = vn((XX - sway) / 8.0, YY / 2.5, 1.0, seed) * 0.7 + 0.3 * vn((XX + 0.5 * sway) / 3.5, YY / 1.5, 1.0, seed + 1)
        a = np.maximum(a, strength * across * ends * np.clip(0.35 + breaks * 0.9, 0, 1))
    a = a * (1 - thin * 0.5 * (1 - np.cos(ph)))
    return np.round(np.clip(a, 0, 0.85) * 8) / 8


def lay_mist(im, a, lit_row):
    """Mix the image toward the mist's colour: cream where the sun lies on its top, a cooler grey-blue below."""
    t = np.clip((YY - lit_row) / 4.0, 0, 1)[..., None]
    col = MIST_LIT * (1 - t) + MIST_COOL * t
    im[:] = im * (1 - a[..., None]) + col * a[..., None]


# ---- the cabin

def cabin(T, x, foot, w=6):
    """A small historic ranch cabin of logs at the valley's edge, its long side to us: a pitched tin roof (a lit ridge, the roof's face a step darker, a pale eave), walls of level log
    courses in two tones, a dark door near one end; no window, no sign, no chimney."""
    T.put((XX >= x + 1) & (XX < x + w - 1) & (YY == foot - 4), 'nm_granite', 7.6)
    T.put((XX >= x) & (XX < x + w) & (YY == foot - 3), 'nm_granite', 6.4)
    T.put((XX >= x) & (XX < x + w) & (YY >= foot - 2) & (YY <= foot), 'nm_wicker', np.where(YY % 2 == foot % 2, 3.6, 2.4))
    T.put((XX == x + w - 2) & (YY >= foot - 1) & (YY <= foot), 'nm_wicker', 0.6)


# ---- the elk: hand-drawn in profile, facing left (flipped for those facing right)
# T tan body, t its shade under the belly, N the dark brown neck, M the mane darker under it, H the head, h the dark muzzle, E an ear, R the pale rump patch, r its shaded edge,
# l a near leg, L a far leg; the bull's body B and b paler, A an antler's beam and a its tines and tips.

ELK = {
    'bull7': {
        'up': ['..........a.f...',
               '.......a.aAfF...',
               '......a.AAfF....',
               '.......AAfF.....',
               '......aAfF......',
               '.......AF.......',
               '...hHHHE........',
               '...HHHNN........',
               '.....MNNN.......',
               '.....MNNNBBBBBRR',
               '......MNBBBBBBRR',
               '.......bbbbbbbR.',
               '.......ll.L..lL.',
               '.......l..L..l.L',
               '.......l..L..l.L',
               '.......l..L..l.L'],
        'mid': ['................',
                '................',
                '.........a.f....',
                '......a.aAfF....',
                '.....a.AAfF.....',
                '......AAfF......',
                '.....aAfF.......',
                '......AF........',
                '..hHHHE.........',
                '...HHNNN........',
                '....MNNNBBBBBBRR',
                '.....MNNBBBBBBRR',
                '.......bbbbbbbR.',
                '.......ll.L..lL.',
                '.......l..L..l.L',
                '.......l..L..l.L',
                '.......l..L..l.L'],
        'graze': ['................',
                  '................',
                  '................',
                  '................',
                  '................',
                  '.......a.f......',
                  '....a.aAfF......',
                  '...a.AAfF.......',
                  '....AAfF........',
                  '...aAF..........',
                  '....AEN.........',
                  '....HNNNNBBBBBRR',
                  '...HHMNNBBBBBBRR',
                  '..HH.M.bbbbbbbR.',
                  '..h....ll.L..lL.',
                  '.......l..L..l.L',
                  '.......l..L..l.L',
                  '.......l..L..l.L'],
    },
    'bull6': {
        'up': ['.........a.f..',
               '......a.aAfF..',
               '.......AAfF...',
               '......aAfF....',
               '......AF......',
               '..hHHHE.......',
               '...HHNN.......',
               '....MNNN......',
               '....MNNBBBBBRR',
               '.....MNBBBBBRR',
               '......bbbbbbR.',
               '......l.L..lL.',
               '......l.L..l.L',
               '......l.L..l.L'],
        'mid': ['..............',
                '..............',
                '........a.f...',
                '.....a.aAfF...',
                '......AAfF....',
                '.....aAfF.....',
                '.....AF.......',
                '.hHHHE........',
                '..HHNNN.......',
                '...MNNNBBBBBRR',
                '....MNBBBBBBRR',
                '......bbbbbbR.',
                '......l.L..lL.',
                '......l.L..l.L',
                '......l.L..l.L'],
        'graze': ['..............',
                  '..............',
                  '..............',
                  '..............',
                  '......a.f.....',
                  '...a.aAfF.....',
                  '....AAfF......',
                  '...aAF........',
                  '...AEN........',
                  '...HNNNBBBBBRR',
                  '..HHMNNBBBBBRR',
                  '.HH.M.bbbbbbR.',
                  '.h....l.L..lL.',
                  '......l.L..l.L',
                  '......l.L..l.L'],
    },
    'cow6': {
        'graze': ['....NNTTTTTTRR',
                  '...NNNTTTTTTRR',
                  '..NNM.ttttttR.',
                  '.NNM..l.L..lL.',
                  'HHH...l.L..l.L',
                  'hHH...l.L..l.L'],
        'look': ['.E............',
                 'HHHN..........',
                 'hHHNN.........',
                 '..NNNTTTTTTRR.',
                 '...NNTTTTTTRR.',
                 '....MttttttR..',
                 '.....l.L..lL..',
                 '.....l.L..l.L.',
                 '.....l.L..l.L.'],
    },
    'cow5': {
        'graze': ['...NNTTTTTRR',
                  '..NNNtttttRR',
                  '.NNM.lL..lL.',
                  'HHH..lL..l.L',
                  'hHH..lL..l.L'],
        'look': ['E...........',
                 'HHN.........',
                 'hHNN........',
                 '.NNNTTTTTRR.',
                 '..NMtttttRR.',
                 '....lL..lL..',
                 '....lL..l.L.',
                 '....lL..l.L.'],
    },
    'cow4': {
        'graze': ['..NNTTTTRR',
                  '.NNNttttRR',
                  'HHN.lL..lL',
                  'hH..lL..l.L'],
        'look': ['EHH.......',
                 'hHNN......',
                 '.NNNTTTTRR',
                 '..NtttttR.',
                 '...lL..lL.',
                 '...lL..l.L'],
    },
    'calf4': {
        'graze': ['..NTTTTR',
                  '.NNttttR',
                  'HH.lL.lL',
                  'hH.lL.lL'],
        'stand': ['E.......',
                  'HHN.....',
                  'hNNTTTR.',
                  '..NttttR',
                  '..lL..lL',
                  '..lL..l.'],
    },
    'calf3': {
        'stand': ['E......',
                  'HNTTTR.',
                  '.l.L.lL',
                  '.l.L.l.'],
        'graze': ['.NTTTR',
                  'NNtttR',
                  'HH.l.l'],
    },
}


def hide(kind):
    """Each elk's colours: lit by the low sun from the east (left) on its back; the bull paler, his neck and mane darker."""
    if kind.startswith('bull'):
        return dict(B=('nm_valles_elk', 7.6), b=('nm_valles_elk', 6.4), N=('nm_valles_elk', 2.4), M=('nm_valles_elk', 1.4), H=('nm_valles_elk', 3.6), h=('nm_valles_elk', 1.6), E=('nm_valles_elk', 4.4),
                    R=('nm_valles_elk', 9.2), r=('nm_valles_elk', 8.0), l=('nm_valles_elk', 2.6), L=('nm_valles_elk', 1.8), A=('nm_valles_antler', 2.6), a=('nm_valles_antler', 4.6), F=('nm_valles_antler', 3.6), f=('nm_valles_antler', 5.4))
    return dict(T=('nm_valles_elk', 6.6), t=('nm_valles_elk', 5.4), N=('nm_valles_elk', 2.6), M=('nm_valles_elk', 1.8), H=('nm_valles_elk', 3.8), h=('nm_valles_elk', 1.8), E=('nm_valles_elk', 4.6),
                R=('nm_valles_elk', 9.2), r=('nm_valles_elk', 8.0), l=('nm_valles_elk', 2.8), L=('nm_valles_elk', 2.0))


SHOULDER = {'bull7': (7, 1.5), 'bull6': (6, 1.5), 'cow6': (6, 1.4), 'cow5': (5, 1.4), 'cow4': (4, 1.4), 'calf4': (4, 1.0), 'calf3': (3, 1.0)}


def herd(T, cam, band, p):
    """Each elk (kind, x of the sprite's left, faces right, what it does) at the distance its size gives, on that distance's foot row, farthest first. First every elk's shadow: each
    pixel of it laid along the grass away from the low sun (to the right and a little toward us, from the row under its hooves), the grass a step and a half darker there."""
    placed = []
    for kind, x, right, does in sorted(band, key=lambda b: SHOULDER[b[0]][0] / SHOULDER[b[0]][1]):
        rows_, m = SHOULDER[kind]
        z = cam.f * m / rows_
        foot = int(round(cam.row(0.0, z) - 0.5))
        pose = does(p) if callable(does) else does
        placed.append((kind, ELK[kind][pose], x, foot, right))
    grass = T.isa('nm_grass', 'nm_valles_meadow')
    shade = np.zeros((N, N), bool)
    for kind, rows, x, foot, right in placed:
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if right else row):
                if ch != '.':
                    hgt = len(rows) - 1 - j
                    sy = int(round(foot + 1 + 0.25 * hgt))
                    for sx in range(int(round(x + i + 0.8 * hgt)), int(round(x + i + 0.8 * (hgt + 1))) + 1):
                        if 0 <= sx < N and 0 <= sy < N:
                            shade[sy, sx] = True
    shade &= grass
    T.step[shade] = np.clip(T.step[shade] - 1.5, 0, 10)
    for kind, rows, x, foot, right in placed:
        T.sprite(rows, x, foot, hide(kind), flip=right)


def bull_pose(p):
    """The bull: head up at frame 0 and held, lowered to graze, and lifted again over three poses and held into the join."""
    return 'up' if p < 12 or p >= 27 else 'mid' if p in (12, 25, 26) else 'graze'


def cow_pose(p):
    """A cow near the bull looks up while his head is down, and grazes again before he lifts it."""
    return 'look' if 15 <= p < 22 else 'graze'


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(80.0, 31, 4.5),
        sky=[(0, 5.0), (10, 5.8), (22, 7.0), (31, 7.8)],
        glow=(-4, 30, 18, 0.9),
        far=dict(cx=40, top=16, hw=(30, 34), foot=31, tuft=True, bumps=0.9, round_=1.1, ramp='nm_valles_far', lit=5.2, shade=3.6, aspen=3.4, stands=((50, 22, 2.6, 1.6),), aspen_ramp='nm_valles_aspen', seed=5, low=0.8),
        rim=[dict(cx=12, top=19, hw=(20, 15), foot=32, lit=4.8, shade=2.6, tips=0.18, aspen=3.4, stands=((18, 25, 1.8, 1.6), (15, 28, 1.2, 1.0)), seed=21, low=0.4),
             dict(cx=58, top=18, hw=(13, 18), foot=32, lit=4.4, shade=2.4, tips=0.2, aspen=3.2, stands=((53, 23, 2.0, 1.8), (58, 26, 1.4, 1.4), (61, 22, 1.0, 1.0)), seed=33, low=0.4),
             dict(cx=33, top=23, hw=(14, 14), foot=32, lit=4.6, shade=2.6, tips=0.16, aspen=3.4, stands=(), seed=27, low=0.4),
             dict(cx=46, top=26, hw=(8, 8), foot=32, lit=4.4, shade=2.6, tips=0.2, aspen=3.4, stands=(), seed=29, low=0.5, rag=0.6)],
        spur=dict(cx=-6, top=9, hw=(12, 26), foot=35, lit=4.0, shade=1.8, tips=0.3, aspen=3.4, stands=((5, 21, 2.2, 2.6), (9, 26, 1.6, 1.6), (3, 28, 1.4, 1.2)), seed=41, low=0.2),
        cabin=(21, 35),
        creek=[(-3, 65.0), (4, 61.0), (12, 56.6), (14, 52.6), (19, 48.6), (17, 45.6), (10, 43.6), (12, 41.2), (18, 39.6),
               (15, 37.6), (17, 36.0), (22, 34.8), (19, 33.7), (24, 32.7), (30, 31.9)],
        mist=[(31.5, 4.5, 2.0, 0.9, -10, 74), (34.6, 2.4, 1.6, 0.6, 26, 56)],
        band=[('cow4', 2, True, cow_pose), ('cow6', 40, False, 'graze'), ('calf4', 56, False, 'graze'),
              ('bull7', 22, False, bull_pose)],
        mist_lit=29),
    False: dict(
        cam=(64.0, 40, 4.5),
        sky=[(0, 5.0), (12, 5.8), (26, 6.8), (40, 7.8)],
        glow=(-4, 38, 16, 0.9),
        far=dict(cx=38, top=29, hw=(28, 30), foot=40, tuft=True, bumps=0.8, round_=1.1, ramp='nm_valles_far', lit=5.2, shade=3.6, aspen=3.4, stands=(), aspen_ramp='nm_valles_aspen', seed=5, low=0.8),
        rim=[dict(cx=4, top=22, hw=(14, 14), foot=41, lit=4.8, shade=2.6, tips=0.18, aspen=3.4, stands=((7, 31, 1.8, 1.8), (3, 35, 1.2, 1.0)), seed=21, low=0.4),
             dict(cx=61, top=23, hw=(12, 12), foot=41, lit=4.4, shade=2.4, tips=0.2, aspen=3.2, stands=((56, 30, 1.8, 1.8), (60, 33, 1.2, 1.0)), seed=33, low=0.4),
             dict(cx=30, top=32, hw=(12, 12), foot=41, lit=4.6, shade=2.6, tips=0.16, aspen=3.4, stands=(), seed=27, low=0.4),
             dict(cx=45, top=35, hw=(7, 7), foot=41, lit=4.4, shade=2.6, tips=0.2, aspen=3.4, stands=(), seed=29, low=0.5, rag=0.6)],
        spur=dict(cx=-10, top=24, hw=(12, 22), foot=43, lit=4.0, shade=1.8, tips=0.3, aspen=3.8, stands=((4, 33, 1.6, 1.8),), seed=41, low=0.2),
        cabin=(17, 44),
        creek=[(-3, 65.0), (3, 62.0), (10, 58.6), (13, 55.2), (17, 52.6), (15, 50.4), (9, 49.0), (11, 47.6), (17, 46.6),
               (15, 45.2), (17, 44.2), (22, 43.0), (19, 42.2), (24, 41.4), (30, 40.8)],
        mist=[(40.5, 4.0, 1.8, 0.9, -10, 74), (43.4, 2.2, 1.4, 0.6, 26, 56)],
        band=[('cow4', 49, False, cow_pose), ('calf3', 41, False, 'graze'), ('cow5', 0, True, 'graze'), ('bull6', 25, False, bull_pose)],
        mist_lit=38),
}


def scene(art, p=0, herd_on=True):
    """The Tones of one pose, and the mist's cover over it."""
    P = PLAN[art]
    cam = Camera(*P['cam'], cx=32.0)
    T = Tones()
    sky(T, P['sky'], ramp='nm_day', glow=P['glow'])
    dome(T, **P['far'])
    for d in P['rim']:
        dome(T, **d)
    line, wet = creek_line(cam, P['creek'])
    valle(T, cam, wet)
    creek(T, cam, line, wet)
    dome(T, **P['spur'])
    cabin(T, *P['cabin'], w=6 if art else 5)
    if herd_on:
        herd(T, cam, P['band'], p)
    uncross(T)
    return T, mist_alpha(P['mist'], p), P['mist_lit']


def frame_at(p, art):
    T, a, lit = scene(art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    lay_mist(im, a, lit)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'valle')


def face_sky_stops():
    P = PLAN[False]
    out = []
    gx, gy, r, up = P['glow']
    for y in range(0, 28):
        s = np.interp(y, [a for a, _ in P['sky']], [b for _, b in P['sky']]) + up * np.exp(-((18 - gx) / r) ** 2 - ((y - gy) / r) ** 2)
        out.append((y, pk.shade('nm_day', round(float(np.clip(s, 0, 10)) * 4) / 4)))
    return out


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(c)) for t in TEXT for _, c in face_sky_stops()) >= 4.55
    skies = {'valle morning': face_sky_stops()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
