"""white-sands-dusk: white gypsum dunes turn pink and blue at dusk at White Sands, children slide down a slip face on saucers one after another, long shadows, dark mountains; New Mexico, on a
64x64 LED panel.

The picture. Dusk at White Sands, looking north across the gypsum dunes, the sun just down behind the dunes on our left. The sky deepens from apricot along the horizon to violet overhead, warmest
low on the left. The San Andres Mountains lie along the horizon as a dark violet band. Under them a pale field of far dunes, then two dunes in the middle distance, a soaptree yucca on one, and
the near dune: a solid hill with a gentle windward back on the left, cream and peach in the low light and filled with fine even wind ripples, a sharp crest curving down and away in an S
from its rounded summit, rose where the afterglow catches it, and on the right its steep slip face in warm blue-grey shade down to a firm, darker interdune flat, where the near dune's long
shadow falls toward us. Soaptree yuccas (pale trunks, round grey-green heads over straw skirts of dead leaves, tall dry stalks) and low sage and rabbitbrush stand on the backs and flats.
Saucer tracks run down the slip face.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Three children in plain modern clothes come over the summit one after another, each carrying a round plastic
saucer, sit on it just under the crest, push off and slide down the slip face with their arms up, leaving a fresh track behind, stop at the foot by a parent waiting there, get up and walk off
to climb again. A short quiet with only the parent and the tracks softening comes before the first child shows again. Frame 0: one child mid-slide with arms up, the next sitting ready at the
top, the one before standing at the foot.

The face. The sky holds the clock; the dunes, the children and the parent all lie below row 40, so nothing beside the clock changes.

Scale (a child is 1.2 m, an adult 1.7 m). Art: the near dune about 3.4 m from foot to summit at about 8 px a metre; a child standing 10 rows, sitting with arms up 9, a saucer 0.65 m (5 px)
across; the parent 14 rows; a young soaptree yucca 1.5 m (12 rows) on the near back, an older one 3 m at about 4 px a metre on the middle dune. Face: about 6 px a metre; a child 7 rows, the
parent 10.

Ramps: the series' nm_* from Balloon Glow, and nm_sands_sky (the dusk sky over the dunes, violet to apricot), nm_sands (gypsum at dusk, warm blue-grey shade to cream and peach),
nm_sands_rose (the same sand where the afterglow catches the crests) and nm_sands_leaf (yucca heads and shrubs, grey-green).
Helpers: the opener's `Tones`, `poly`, `curve`, `uncross`, `inks`, `vn`, `ease`, `whole`, `colours`, `beat`, `sky`, `ridge`; here `dune` (a solid dune in screen space: lit rippled back,
sharp curved crest, slip face in shade), `shadow` (a long shadow laid on lit sand), `far_field`, `yucca`, `shrub`, `floor`, `tracks`, `children`, `parent`."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'white-sands-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "White Sands", "category": "nature",
        "description": "White gypsum dunes turn pink and blue at dusk at White Sands under the dark San Andres Mountains, children sliding down a slip face on saucers one after another, long shadows. "
                       "#newmexico #whitesands #pixelart"}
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
pk.register_ramps({
    # ---- White Sands
    # the dusk sky over the dunes: deep violet overhead (0-2), plum (3-5), rose (6-7), apricot along the horizon (8-10)
    'nm_sands_sky': pk.make_ramp(['#160F36', '#2C2160', '#553A7E', '#965A8C', '#DC8E88', '#FFC89C']),
    # gypsum at dusk: warm blue-grey shade (0-3), grey where shade meets light (4-5), cream sand (6-7), peach and apricot in the low light (8-10)
    'nm_sands': pk.make_ramp(['#282A42', '#4A5068', '#857F8A', '#C4A898', '#EECAA8', '#FFEED6']),
    # the same sand where the afterglow catches it, along the crests: its light steps rose
    'nm_sands_rose': pk.make_ramp(['#282A42', '#4A5068', '#857F8A', '#C89EA2', '#F2BCB0', '#FFE4D8']),
    # the soaptree yucca's head and the low shrubs: grey-green leaves, no greener than sage
    'nm_sands_leaf': pk.make_ramp(['#262A30', '#464E4A', '#6C7666', '#94A086', '#BCC4A6', '#E4E8D2']),
})
FINE = ('nm_day', 'nm_desert_blue', 'nm_sunset', 'nm_dusk', 'nm_night', 'nm_haze', 'nm_river', 'nm_grass', 'nm_sands_sky', 'nm_sands', 'nm_sands_rose')      # ramps laid in quarter steps; the others in half steps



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


def ridge(T, line, foot, step=1.2, base_lift=0.8, ramp='nm_haze', spurs=(), seed=3, rough=0.7):
    """A far range's silhouette from a skyline of (x, row) points down to row `foot`, roughened a little along the crest; it lifts toward the haze at its foot. spurs: (x, row, length, slope)
    slanting ridges a quarter step lighter, so the face is not a flat cut-out."""
    top = curve(line, XX) + rough * (vn(XX / 1.6, 0 * XX, 1.0, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    lift = base_lift * np.clip((YY - top) / max(1.0, foot - float(np.min(top))), 0, 1)
    T.put(on, ramp, whole(step + lift, 4))
    for x0, y0, length, slope in spurs:
        for i in range(int(length)):
            x, y = x0 + i, y0 + i * slope
            if 0 <= int(round(x)) < N and 0 <= int(round(y)) < N and on[int(round(y)), int(round(x))]:
                T.dot(x, y, ramp, step + 0.5 + lift[int(round(y)), int(round(x))])
    return on


# ---- the dunes, drawn in screen space: a solid hill each, lit back, sharp curved crest, slip face to the foot

def dune(T, top, brink, lit=7.0, shade=3.0, span=(-1, N), ripples=0.5, seed=5, haze=0.0):
    """One dune. top: its skyline, (x, row) points, wider than tall, a rounded summit, the windward side gentle and the lee side steep. brink: (row, column) points of the sharp crest from
    the summit down across the dune, curving, ending before the ground. Left of the brink the windward back faces the low sun and is lit along nm_sands, a little brighter toward the crest and
    higher up, with fine wind ripples nested along the slope; right of it the slip face is in blue shade, darkest just under the brink and lifting toward its foot with light thrown up from the
    floor. Below the brink's end the edge between them softens, so the crest ends before the ground. haze: steps the whole dune is drawn toward the far haze (4.6)."""
    sk = curve(top, XX)
    on = (YY >= np.round(sk)) & (XX >= span[0]) & (XX <= span[1])
    rows = [r for r, _ in brink]
    bx = np.interp(YY + 0.5, rows, [x for _, x in brink])
    over = np.clip(YY + 0.5 - rows[-1], 0, None)
    soft = 0.45 + 0.55 * over
    side = np.clip((XX + 0.5 - bx) / soft + 0.5, 0, 1)
    side = side * np.clip(1 - over / 9.0, 0.35, 1) + (1 - np.clip(1 - over / 9.0, 0.35, 1)) * side ** 0.6 * 0.6
    depth = np.clip((YY - sk) / 16.0, 0, 1)
    near = np.clip(1 - (bx - (XX + 0.5)) / 3.0, 0, 1) * (XX + 0.5 < bx)
    lt = lit - 0.9 * depth + 0.5 * near + 0.3 * (vn(XX, YY, 7.0, seed) - 0.5)
    if ripples:
        # ripples: nested along the slope under the skyline, closer together high up and farther apart near us, broken into long soft strokes
        # fine, even wind ripples: parallel curves nested under the skyline, each a lit row over a shaded one, closer together high up and farther apart near us
        u = np.clip(YY - sk + 0.6 * (vn(XX, YY * 0.5, 9.0, seed + 1) - 0.5), 0, None) ** 0.8
        ph = np.sin(u * 2.6 + 0.12 * XX)
        on_slope = (YY - sk > 1.5) & (near < 0.6)
        lt = lt - ripples * ((ph > 0.72) & on_slope) + 0.5 * ripples * ((ph < -0.72) & on_slope)
    sh = shade - 0.6 * np.clip(1 - (XX + 0.5 - bx) / 2.5, 0, 1) * (XX + 0.5 >= bx) + 1.0 * np.clip((YY - sk) / 18.0, 0, 1)
    step = lt * (1 - side) + sh * side
    if haze:
        step = step + (4.6 - step) * haze
    T.put(on, 'nm_sands', whole(step, 4))
    # the afterglow catches only the upper crest: there the lit sand turns rose
    rose = on & (side < 0.5) & (near > 0.2) & (YY < rows[0] + 0.55 * (rows[-1] - rows[0])) & (haze < 0.2)
    T.put(rose, 'nm_sands_rose', whole(step + 0.3, 4))
    return on, side


def shadow(T, pts, to=3.0, keep=0.25, under=None):
    """A long shadow laid on the sand inside the polygon pts: lit gypsum drops toward the shade's tone `to`, keeping a little of its own variation, with a one-pixel half-tone edge."""
    m = poly(pts).astype(float)
    if under is not None:
        m = m * under
    edge = (np.roll(m, 1, 0) + np.roll(m, -1, 0) + np.roll(m, 1, 1) + np.roll(m, -1, 1)) / 4
    a = np.where(m > 0, 1.0, 0.0)
    a = np.where((m > 0) & (edge < 1), 0.75, a)
    a = np.where((m == 0) & (edge > 0), 0.25, a)
    sand = T.isa('nm_sands', 'nm_sands_rose') & (T.step > to)
    new = to + keep * (T.step - to)
    T.step = np.where(sand & (a > 0), T.step + (new - T.step) * a, T.step)


def far_field(T, row, humps, deep=8, seed=9):
    """The far dune field under the mountains: a pale band of low dunes in haze from row `row` down. humps: (x, row of its summit, half width, slant), each a low soft swell lit on its left,
    its crest slanting down to the right into a short shade and a thin long shadow along the band."""
    T.put((YY >= row) & (YY <= row + deep), 'nm_sands', whole(3.0 + 0.25 * (vn(XX, YY, 3.0, seed) - 0.5) + 0.1 * (YY - row), 4))
    for x, top, w, slant in humps:
        h = (row + 1.0 - top) * np.exp(-((XX + 0.5 - x) / w) ** 2 * 1.6)
        sk = row + 1.0 - h
        on = (YY + 0.5 >= sk) & (YY <= row + deep) & (np.abs(XX + 0.5 - x) < 1.6 * w)
        bx = x + 0.5 + slant * (YY + 0.5 - top)
        side = np.clip((XX + 0.5 - bx) / 1.6 + 0.5, 0, 1)
        lift = np.clip(1 - (YY + 0.5 - sk) / 4.0, 0, 1)
        st = (4.4 + 0.9 * lift) * (1 - side) + 3.0 * side
        T.put(on & (YY + 0.5 < row + deep - 1), 'nm_sands', whole(st, 4))
        crest = (np.abs(YY + 0.5 - sk) < 0.6) & (XX + 0.5 < bx) & on
        T.put(crest, 'nm_sands_rose', 6.8)


# ---- the soaptree yucca: stiff narrow leaves from one base, its dry flower stalk standing above

YUCCA = {
    # G leaves lit from the left, g leaves away from it (grey-green): an irregular spray of stiff leaves radiating out and up, some spikes longer; w the ragged straw fringe of dead leaves
    # hugging the trunk under the head, narrower than it and tapering down; t the pale trunk, thicker and bent toward its foot; y the tall dry flower stalk, Y its seed pods.
    # 'big' has a second, shorter stem; 'small' is a spray on a short trunk with its stalk
    'big': ['........y.......',
            '.......YyY......',
            '........y.......',
            '.......Y.y......',
            '...G.....y...g..',
            '....G..G.y.g....',
            '.G...GG.yg..g...',
            '..G..GGGgg.g..g.',
            'G..GGGGGggggg...',
            '.GG.GGGGgggg.gg.',
            '...GGGGGGgg.....',
            '.G.GGGGGgggg.g..',
            'G..G.GGwgg..g...',
            '.....wwwwg......',
            '......www...G.g.',
            '......ww..G.Gg..',
            '.......t...GGgg.',
            '.......t..G.wg.g',
            '......tt....w...',
            '......tt....t...',
            '.....ttt...tt...',
            '.....ttt...tt...'],
    'small': ['....y..',
              '...YyY.',
              '....y..',
              '.G..y.g',
              'G.GGyg.',
              '.GGGgg.',
              'G.GGggg',
              '..Gwg..',
              '...w...',
              '..tt...'],
}
SHRUB = {
    # low rounded shrubs, wider than tall: s sage leaves lit, S sage away from the light, b rabbitbrush's faded yellow tips
    'sage': ['.sssS.',
             'sssSSS',
             'ssSSSS'],
    'rabbit': ['..b.b..',
               '.bsbsS.',
               'ssssSSS',
               '.ssSSS.'],
    'tiny': ['ssS',
             'sSS'],
}


def yucca(T, x, foot, kind='big', flip=False):
    """A soaptree yucca in October: pale trunks, each topped by a dense round head of stiff narrow grey-green leaves over a straw skirt of dead ones, and a tall dry pale flower stalk well
    above. 'big' is 22 rows with a second, shorter stem; 'small' 10."""
    leg = dict(G=('nm_sands_leaf', 4.8), g=('nm_sands_leaf', 3.4), w=('nm_grass', 5.0), t=('nm_tan', 4.4), y=('nm_grass', 6.8), Y=('nm_grass', 8.4))
    T.sprite(YUCCA[kind], x, foot, leg, flip=flip)


def shrub(T, x, foot, kind='sage'):
    T.sprite(SHRUB[kind], x, foot, dict(s=('nm_sands_leaf', 5.6), S=('nm_sands_leaf', 4.2), b=('nm_cottonwood', 5.6)))


# ---- the children and the parent

# kids seen from the side, facing down the slip face (to the right). h hair, s skin, c coat, C coat lit, d trousers, k shoes, o saucer's top, w its rim lit, u its underside.
KIDS = {
    'art': {
        'stand': ['.hh..',
                  'hhs..',
                  '.cc..',
                  'occc.',
                  'occc.',
                  'occ..',
                  '.dd..',
                  '.dd..',
                  '.d.d.',
                  '.k.k.'],
        'sit': ['..hh...',
                '.hhs...',
                '..cc...',
                '..ccc..',
                '..ccdd.',
                '.wwwwkw',
                '..uuuu.'],
        'slide': ['s....s.',
                  'c....c.',
                  '.c..c..',
                  '.chhc..',
                  '.chsc..',
                  '..cc...',
                  '..ccdd.',
                  '.wwwwkw',
                  '..uuuu.'],
    },
    'face': {
        'stand': ['hh..',
                  'hs..',
                  'occ.',
                  'occ.',
                  '.dd.',
                  '.dd.',
                  '.kk.'],
        'sit': ['.hh..',
                '.hs..',
                '.ccd.',
                'wwwwk',
                '.uuu.'],
        'slide': ['s...s',
                  '.chc.',
                  '..s..',
                  '.ccd.',
                  'wwwwk',
                  '.uuu.'],
    },
}

PARENT = {
    # an adult in profile, facing left up the slope toward the children: hair, a nose and an ear, a jacket, jeans, hands in pockets
    'art': ['..hhh.',
            '.shhh.',
            'sssh..',
            '.ss...',
            '.jjjj.',
            'jjjjjj',
            'jjjjjJ',
            'jjjjj.',
            '.jjjj.',
            '.pppp.',
            '.pp.p.',
            '.pp.p.',
            '.pp.p.',
            'kk.kk.'],
    'face': ['.hhh',
             'sshh',
             '.ss.',
             'jjjj',
             'jjjJ',
             'jjjj',
             '.pp.',
             '.pp.',
             '.pp.',
             'kkk.'],
}


def kid_ink(skin, hair, coat, saucer, light=0.0, cap=None):
    """A child's legend: light 0..1 is the low sun on them (at the summit), else the blue shade of the slip face. cap: a plain knit cap over the hair, (ramp, step)."""
    return dict(h=(cap[0], cap[1] + 1.2 * light) if cap else ('nm_hair', hair + 1.2 * light), s=('nm_skin', skin + 1.0 * light), c=(coat[0], coat[1] + 1.6 * light), C=(coat[0], coat[1] + 2.6 * light),
                d=('nm_denim', 1.6 + 1.2 * light), k=('nm_steel', 1.0), o=(saucer[0], saucer[1] + 1.4 * light), w=(saucer[0], saucer[1] + 1.2 + 1.4 * light),
                u=(saucer[0], saucer[1] - 1.4))


# ---- the story: three children in turn come over the summit, sit on their saucers, slide down the slip face with their arms up, stop at the foot by the parent and walk off

SLIDE = [0.05, 0.15, 0.3, 0.48, 0.67, 0.85, 1.0]       # where a slide has got to, pose by pose: away slowly, fast in the middle, easing at the foot
GO = 15                                                 # poses a child is in sight: over the summit (2), sitting (2), sliding (7), stopped (1), up (1), walking off (2)


def kid_at(q, P):
    """A child q poses after its head first shows over the summit: (pose, x, foot, light, slid) or None when out of sight; x is the sprite's middle column; slid how far down the lane."""
    A, B, F, S = P['path']
    if q < 0 or q >= GO:
        return None
    if q == 0:
        return 'stand', A[0], A[1] + P['rise'], 1.0, 0.0
    if q == 1:
        return 'stand', A[0], A[1], 1.0, 0.0
    if q in (2, 3):
        return 'sit', B[0], B[1], 0.3, 0.0
    if q < 11:
        f = SLIDE[q - 4]
        return 'slide', B[0] + (F[0] - B[0]) * f, B[1] + (F[1] - B[1]) * f, 0.0, f
    if q == 11:
        return 'sit', S[0], S[1], 0.0, 1.0
    if q == 12:
        return 'stand', S[0], S[1], 0.0, 1.0
    return 'stand', S[0] + P['walk'] * (q - 12), S[1], 0.0, 1.0


def fresh_at(q):
    """How fresh a child's track is q poses after it first showed: dark while it slides and for a little after, softening over eleven poses."""
    if q < 4:
        return 0.0
    if q <= 10:
        return 1.0
    return float(np.clip(1 - (q - 10) / 11.0, 0, 1))


def tracks(T, P, p, slip):
    """The saucers' tracks down the slip face: each lane a shallow groove 2 px wide, always a little darker where many have slid before, darker still and with a soft lit lip on its upper side
    where a child has just gone down, the newest part reaching only as far as the child has got."""
    for li, dx in enumerate(P['lanes']):
        (x0, y0), (x1, y1) = (P['path'][1][0] + dx, P['path'][1][1]), (P['path'][3][0] + dx * 0.4, P['path'][3][1])
        vx, vy = x1 - x0, y1 - y0
        L2 = vx * vx + vy * vy
        t = np.clip(((XX + 0.5 - x0) * vx + (YY + 0.5 - y0) * vy) / L2, 0, 1)
        d = ((XX + 0.5 - x0) * vy - (YY + 0.5 - y0) * vx) / np.sqrt(L2)        # across the lane; negative on its upper (left) side
        groove = (np.abs(d) < 1.0) & slip
        lip = (d < -1.0) & (d > -2.0) & slip
        fresh = np.zeros((N, N))
        for k, kid in enumerate(P['kids']):
            if kid['lane'] != li:
                continue
            q = (p + P['start'] - kid['at']) % BEATS
            st = kid_at(q, P)
            reach = st[4] if st else 1.0
            fresh = np.maximum(fresh, fresh_at(q) * (t <= reach + 0.02))
        sand = T.isa('nm_sands')
        T.step = np.where(groove & sand, T.step - 0.2 - 0.8 * fresh, T.step)
        T.step = np.where(lip & sand, T.step + 0.5 * fresh, T.step)


def children(T, P, p, clip):
    """Every child in sight at pose p, farthest along first; while one climbs over the summit only what stands above the near dune's skyline shows."""
    sp = KIDS[P['kind']]
    out = []
    for k, kid in enumerate(P['kids']):
        q = (p + P['start'] - kid['at']) % BEATS
        st = kid_at(q, P)
        if st:
            out.append((q, k, st))
    for q, k, (pose, x, foot, light, _) in sorted(out, key=lambda o: -o[0]):
        kid = P['kids'][k]
        rows = sp[pose]
        x0 = int(round(x - len(rows[-1]) / 2))
        f = int(round(foot))
        ink = kid_ink(kid['skin'], kid['hair'], kid['coat'], kid['saucer'], light, kid.get('cap'))
        if q == 0:
            under = T.copy()
            T.sprite(rows, x0, f, ink)
            T.step = np.where(clip, under.step, T.step)
            T.name = np.where(clip, under.name, T.name)
        else:
            T.sprite(rows, x0, f, ink)


def parent(T, P):
    x, foot, skin, hair, jacket = P['parent']
    T.sprite(PARENT[P['kind']], x, foot, dict(h=('nm_hair', hair), s=('nm_skin', skin), j=jacket, J=(jacket[0], jacket[1] + 1.0), p=('nm_denim', 1.8), k=('nm_steel', 1.0)))


# ---- the plan of each version

PLAN = {
    True: dict(
        kind='art',
        sky=[(0, 0.6), (10, 1.5), (18, 2.8), (23, 4.6), (27, 6.8), (31, 8.6)],
        glow=(-4, 30, 18, 1.0),
        ridge=dict(line=[(0, 24.5), (4, 22.6), (8, 21.2), (10, 21.6), (13, 23.4), (16, 22.8), (20, 24.6), (25, 26.4), (29, 25.6), (33, 26.8), (38, 28.2), (43, 27.6), (49, 28.8), (56, 29.4), (64, 29.6)], foot=31,
                   step=1.0, base_lift=1.4, rough=0.3, spurs=[(9, 22.4, 5, 0.75), (15, 23.6, 4, 0.7), (29, 26.4, 3, 0.6)]),
        field=(31, [(5, 28.8, 6, 1.4), (19, 29.0, 7, 1.6), (34, 29.4, 6, 1.4), (48, 29.2, 7, 1.6), (61, 29.2, 5, 1.4)]),
        mids=[dict(top=[(-2, 40), (4, 37), (9, 35.8), (13, 36.3), (18, 38), (24, 41)], brink=[(35.8, 9.5), (37, 11.2), (38.5, 13.4), (40, 15)], lit=5.6, shade=3.0, span=(-1, 26), seed=11),
              dict(top=[(27, 42), (35, 39), (42, 37), (48, 36.2), (51, 36.4), (55, 38), (60, 41), (66, 44)], brink=[(36.4, 50), (37.6, 52.4), (39.2, 55.4), (41, 58), (43, 60)], lit=5.6, shade=2.8, haze=0.12,
                   span=(27, 64), seed=12)],
        yuccas=[(45, 43, 'small', False, [(48.5, 42.5), (60, 44.8), (60, 45.8), (48.5, 43.5)])],
        near=dict(top=[(-2, 47), (3, 43.5), (8, 40.5), (13, 38), (17, 36.4), (21, 35.6), (23, 35.6), (26, 36.6), (30, 39), (35, 42.5), (40, 46), (45, 49), (50, 51.5), (56, 53.3),
                       (62, 54.5), (66, 55)],
                  brink=[(35.6, 22.5), (37, 23.6), (39, 25.4), (41, 27.4), (43, 28.6), (46, 29.6), (49, 30.8), (52, 32.6), (55, 34.6)], lit=6.5, shade=2.2, ripples=1.0, seed=13),
        near_yuccas=[(0, 56, 'big', False, [(6.5, 51.4), (21, 53.6), (21, 54.8), (6.5, 52.4)])],
        floor=[(26, 64), (32, 60.4), (40, 57.4), (50, 55.6), (64, 54.8)],
        floor_shade=[(20, 64), (31, 59), (40, 56.4), (46, 56), (54, 60), (60, 64)],
        shrubs=[(38, 63, 'rabbit'), (59, 58, 'sage'), (12, 37, 'tiny'), (60, 44, 'tiny')],
        path=[(22, 35), (29, 40), (46, 56), (49, 59)], rise=6, walk=7,
        lanes=[0.0, 4.0],
        kids=[dict(at=0, lane=0, skin=7.0, hair=4.4, coat=('nm_cloth_red', 3.0), saucer=('nm_cloth_teal', 4.0)),
              dict(at=6, lane=1, skin=3.0, hair=0.6, coat=('nm_cloth_yellow', 3.4), saucer=('nm_cloth_red', 3.4), cap=('nm_fabric_white', 5.6)),
              dict(at=12, lane=0, skin=8.6, hair=6.4, coat=('nm_cloth_teal', 2.6), saucer=('nm_cloth_green', 3.6))],
        parent=(53, 62, 4.4, 1.0, ('nm_cloth_plum', 2.2)),
        start=14),
    False: dict(
        kind='face',
        sky=[(0, 1.0), (14, 2.0), (26, 3.0), (31, 5.2), (35, 7.4), (38, 8.6)],
        glow=(-4, 38, 16, 0.9),
        ridge=dict(line=[(0, 32.6), (4, 31.2), (7, 30.4), (9, 30.8), (12, 32.2), (15, 31.8), (19, 33.2), (24, 34.4), (28, 34), (32, 34.8), (38, 35.8), (44, 35.4), (52, 36.4), (64, 36.8)], foot=38,
                   step=1.0, base_lift=1.2, rough=0.3, spurs=[(11, 31, 3, 0.8), (36, 33.5, 3, 0.7)]),
        field=(38, [(5, 37.0, 5, 1.6), (18, 37.2, 6, 1.8), (33, 37.4, 5, 1.6), (47, 37.2, 6, 1.8), (60, 37.2, 4, 1.6)], 6),
        mids=[dict(top=[(-2, 45), (3, 42.5), (8, 41.6), (12, 42), (17, 44), (22, 46.5)], brink=[(41.6, 8.5), (42.8, 10.2), (44.2, 12.2), (45.5, 13.6)], lit=5.6, shade=3.0, span=(-1, 24), seed=11),
              dict(top=[(26, 47), (33, 44.5), (40, 43), (45, 42.4), (48, 42.6), (52, 44), (57, 46.5), (66, 50)], brink=[(42.6, 47), (43.8, 49.2), (45.4, 51.8), (47, 54)], lit=5.6, shade=2.8, haze=0.12,
                   span=(25, 64), seed=12)],
        yuccas=[(40, 48, 'small', False, [(43.5, 47.5), (53, 49.4), (53, 50.3), (43.5, 48.4)])],
        near=dict(top=[(-2, 52), (3, 49), (8, 46.5), (12, 44.6), (16, 43.4), (19, 43), (21, 43.2), (24, 44.4), (28, 47), (33, 50.5), (38, 53.5), (44, 56.2), (50, 58.2), (57, 59.4), (66, 60)],
                  brink=[(43.2, 20.5), (44.5, 21.6), (46.5, 23.2), (48.5, 24.8), (51, 26), (54, 27.2), (57, 28.8), (60, 30.4)], lit=6.5, shade=2.2, ripples=1.0, seed=13),
        near_yuccas=[(1, 59, 'small', False, [(4.5, 57.4), (15, 59.2), (15, 60.2), (4.5, 58.4)])],
        floor=[(24, 64), (30, 61.4), (38, 59.4), (48, 58.2), (64, 57.6)],
        floor_shade=[(18, 64), (28, 61), (36, 59), (41, 58.8), (48, 61.6), (52, 64)],
        shrubs=[(31, 64, 'sage'), (56, 61, 'tiny'), (11, 44, 'tiny')],
        path=[(20, 42), (25, 46), (40, 59), (43, 61)], rise=4, walk=6,
        lanes=[0.0, 3.0],
        kids=[dict(at=0, lane=0, skin=7.0, hair=4.4, coat=('nm_cloth_red', 3.0), saucer=('nm_cloth_teal', 4.0)),
              dict(at=6, lane=1, skin=3.0, hair=0.6, coat=('nm_cloth_yellow', 3.4), saucer=('nm_cloth_red', 3.4), cap=('nm_fabric_white', 5.6)),
              dict(at=12, lane=0, skin=8.6, hair=6.4, coat=('nm_cloth_teal', 2.6), saucer=('nm_cloth_green', 3.6))],
        parent=(50, 63, 4.4, 1.0, ('nm_cloth_plum', 2.2)),
        start=14),
}


def floor(T, line, shade_pts, seed=15):
    """The interdune flat at the slip face's foot: firmer sand, a little darker than the dunes, meeting the slip face in a soft concave foot; the near dune's long shadow falls across it
    toward us, shade_pts its polygon."""
    f = curve(line, XX)
    on = (YY + 0.5 >= f) & (XX >= line[0][0] - 6) & T.isa('nm_sands', 'nm_sands_rose')
    st = 5.0 + 0.4 * (vn(XX, YY, 3.0, seed) - 0.5) - 0.6 * np.clip(1 - (YY + 0.5 - f) / 2.0, 0, 1)
    T.put(on, 'nm_sands', whole(st, 4))
    shadow(T, shade_pts, to=2.6, keep=0.3, under=on)
    return on


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='nm_sands_sky', glow=P['glow'])
    ridge(T, **P['ridge'])
    far_field(T, *P['field'])
    for m in P['mids']:
        dune(T, **m)
    for x, foot, kind, flip, sh in P['yuccas']:
        shadow(T, sh, to=3.0)
        yucca(T, x, foot, kind, flip)
    on, side = dune(T, **P['near'])
    slip = on & (side > 0.5)
    for x, foot, kind, flip, sh in P['near_yuccas']:
        shadow(T, sh, to=3.0)
        yucca(T, x, foot, kind, flip)
    floor(T, P['floor'], P['floor_shade'])
    for x, foot, kind in P['shrubs']:
        shrub(T, x, foot, kind)
    tracks(T, P, p, slip)
    clip = ~(YY < np.round(curve(P['near']['top'], XX)))
    children(T, P, p, clip)
    parent(T, P)
    uncross(T)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sliders')


def safe_light(ramp, text=TEXT_LIGHT):
    """The highest quarter step up to which every step of a ramp is safe behind the light text pair."""
    s = 0.0
    while s + 0.1 <= 10 and min(pk.contrast(rgb(t), rgb(pk.shade(ramp, s + 0.1))) for t in text) >= 4.55:
        s += 0.1
    return round(s, 1)


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    face_top = max(s for y, s in PLAN[False]['sky'] if y <= 26)
    assert face_top <= safe_light('nm_sands_sky'), (face_top, safe_light('nm_sands_sky'))
    skies = {'white sands dusk': [(y, pk.shade('nm_sands_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
