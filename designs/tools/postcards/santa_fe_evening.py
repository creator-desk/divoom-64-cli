"""santa-fe-evening: low adobe buildings with wooden arcades round a plaza in Santa Fe at blue hour, warm windows, a guitarist on a bench, a thread of wood smoke, gold trees; New Mexico,
on a 64x64 LED panel.

The picture. An autumn evening at blue hour on one side of a plaza of low adobe buildings, looking east, the fronts receding to the right. At the near left a two-storey building, its upper
storey set back, with a rounded adobe chimney from which a thin thread of pinon smoke climbs; along its lower storey a long portal (an arcade): a level beam resting on the corbels (zapatas)
of evenly spaced wooden posts, each corbel wider than its post, the beam ending just past the outer corbels; under it a red board door and deep-set windows, each a single warm pane. Then a
one-storey house with a turquoise door, a window and a row of vigas (the round ends of the roof beams) under its parapet; a low wall; a far building with a second portal and a blue door; one
more beyond. Every parapet's top is rounded, its coping a step paler where it takes the sky. Flagstones run along the fronts and under the portales; in front of them a strip of lawn behind a
low adobe wall, where two cottonwoods stand gold, lit warm from below by the lamps and the windows; then the paved forecourt. On it, against the low wall, a plain wooden bench beside a plain
lamp post (a lantern on a post, no arms), and on the bench a guitarist in a plain green jacket and jeans, medium brown, with a soft cap of dark hair, the head turned three-quarters toward the lamp and looking down at the guitar's neck (one eye seen, the nose's edge and the jaw lit warm by the lamp, the far side in mid-tone), playing an acoustic guitar held across the lap: its
honey body on the right thigh, its neck slanting up to the left hand, a plain headstock. The lamp's light pools warm on the flagstones. The sky deepens from a little rose afterglow low in the
east to deep blue violet overhead, with a few steady stars. No church, bell tower, cross, sign or lettering anywhere.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The guitarist strums: the right hand down on each beat and up between, and sways with the music, the head
leaning one pixel toward the guitar's neck for four poses in eight. The smoke drifts up. Everything else is still: the lamps are steady, the trees windless. Frame 0: the hand down, the head
upright.

The face. The sky holds the clock; the buildings stand below row 30, the trees keep clear of the clock and the date (none of the crowns in columns 18-44 above row 24), the chimney and its
smoke keep to the left-hand columns 0-9, and the stars stay off the clock, so nothing beside the clock changes.

Scale (a person is 1.7 m). One pinhole camera per version, the eye 1.7 m up and level. The line of fronts runs at 58 degrees to the view. Art: f = 56 px a metre at 1 m, horizon on row 36;
the near building 8.8-12.2 m away (6.4-4.6 px a metre, its parapet 3.3 m on rows 26-29, the upper storey's 5.9 m on rows 15-19); its red door 2.1 m at 5.4 px a metre (11 rows); the guitarist
5 m away at 11.2 px a metre: seated 15 rows (the head's top 1.3 m up; standing, 1.7 m would be 19 rows), the bench's seat 0.45 m; the guitar 1 m, 11 px. Face: f = 40, horizon on row 48; the
red door 8 rows, the guitarist at 8 px a metre, seated 11 rows (standing 13.6). Measures: portal 2.1 m deep, beam 2.4-2.65 m on posts 0.26 m wide with corbels 1.0 m long; windows set 0.38 m
deep (0.18 m upstairs), the doors 0.22 m; the lamps 3.1 m; the cottonwoods 5-8 m.

Ramps (nm_*) and the helpers Tones, poly, uncross, inks, vn, ease, whole, colours, beat, curve, sky and stars come from the series' opener, balloon_glow.py (its `ridge`, `field`, `Balloon`
and people are not used here). New here: nm_sf_stone, nm_sf_stone_rose and nm_sf_stone_warm (flagstones from slate through mauve to warm tan, so a lamp's pool on slate passes through mauve,
never grey), nm_sf_lawn, nm_sf_wood (vigas, posts, corbels, beams, latillas, the bench), nm_sf_smoke and nm_sf_guitar. The buildings are traced pixel by pixel from their measures in metres
(`Cam`, `Street`, `Canvas` with a depth for each pixel, `house`, `portal`, `chimney`, `ground`, `low_wall`, `tree`, `lamp`, `bench`), as the Ristras' adobe wall, vigas and door were drawn by
hand: `house` follows that design's approach (rounded parapet, a lit beam end over its own shade, a plain board door with a latch and no cross panel) in perspective. Lamp and window light is
laid in world space (`warmth`), so each lights only what is near it. The guitarist is drawn by hand (`GUITARIST`)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'santa-fe-evening'
FRAMES, SPEED = 48, 200
META = {"title": "Santa Fe Evening", "category": "creative",
        "description": "Low adobe buildings with wooden portales round a plaza in Santa Fe at blue hour: warm windows, gold cottonwoods, a thread of pinon smoke, a guitarist on a bench. "
                       "#newmexico #santafe #pixelart"}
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
FINE = ('nm_day', 'nm_desert_blue', 'nm_sunset', 'nm_dusk', 'nm_night', 'nm_haze', 'nm_river', 'nm_grass',
        'nm_sf_stone', 'nm_sf_stone_rose', 'nm_sf_stone_warm', 'nm_sf_lawn', 'nm_sf_smoke')      # ramps laid in quarter steps; the others in half steps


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

# ---- this design's own ramps
pk.register_ramps({
    # flagstone paving at blue hour, taking the sky: deep blue violet (0-2), slate violet (3-6), pale (7-10)
    'nm_sf_stone': pk.make_ramp(['#121030', '#201E46', '#34325E', '#4C4874', '#6E688E', '#A49CB8']),
    # paving at the edge of a lamp's or window's light: plum (0-2), mauve (3-6), pale rose (7-10); the step between slate and gold, so the edge is mauve, never grey
    'nm_sf_stone_rose': pk.make_ramp(['#1A1232', '#34244A', '#543C5C', '#7A586A', '#A87E80', '#DCB8AA']),
    # paving in lamplight: brown violet (0-2), warm tan (3-6), cream (7-10)
    'nm_sf_stone_warm': pk.make_ramp(['#261A2C', '#4A3038', '#784C42', '#A8704C', '#D49C66', '#F6D4A0']),
    # the plaza's lawn at dusk: blue green dark (0-3), green (4-6), lit olive (7-10)
    'nm_sf_lawn': pk.make_ramp(['#0A1218', '#122024', '#1C322E', '#2A4836', '#486840', '#8C9C5C']),
    # dark stained wood of vigas, posts, corbels, beams, the bench: near black (0-1), brown (2-5), lit (6-10)
    'nm_sf_wood': pk.make_ramp(['#120C16', '#261A22', '#423030', '#664A3C', '#94704E', '#C8A27A']),
    # pinon smoke in the dusk air: violet (0-3), lilac grey (4-10)
    'nm_sf_smoke': pk.make_ramp(['#1C1A3A', '#2E2C52', '#48466C', '#686686', '#9690AA', '#CCC6D6']),
    # a guitar's spruce top and its rim: dark rim (0-3), honey (4-7), pale lit (8-10)
    'nm_sf_guitar': pk.make_ramp(['#1E1014', '#4A2418', '#86481E', '#C07A2E', '#E8AE52', '#FFE2A0']),
})


# ---- the camera: a pinhole at the eye, looking level along +z; x to the right, y up, the paving at y = 0

class Cam:
    """f: px a metre at 1 m; the horizon on row `h`; the eye `eye` m above the paving on column cx."""

    def __init__(self, f, h, eye=1.7, cx=31.5):
        self.f, self.h, self.eye, self.cx = f, h, eye, cx
        self.rx = (XX + 0.5 - cx) / f
        self.ry = (h - (YY + 0.5)) / f

    def col(self, x, z):
        return self.cx + self.f * x / z

    def row(self, y, z):
        return self.h - self.f * (y - self.eye) / z

    def wall(self, p0, u):
        """Where each pixel's ray meets the upright plane through p0 = (x, z) along the level unit vector u: (t, a, y) with t the depth, a the distance along u, y the height."""
        ux, uz = u
        det = -self.rx * uz + ux
        with np.errstate(divide='ignore', invalid='ignore'):
            t = (-p0[0] * uz + ux * p0[1]) / det
            a = (self.rx * p0[1] - p0[0]) / det
        y = self.eye + t * self.ry
        return t, a, y

    def flat(self, y0):
        """Where each ray meets the level plane at height y0: (t, x, z)."""
        with np.errstate(divide='ignore', invalid='ignore'):
            t = (y0 - self.eye) / self.ry
        t = np.where(t > 0, t, np.inf)
        return t, self.rx * t, t


class Street:
    """The plaza's side: the fronts run from Q along d; n points out of the fronts toward the plaza. A place is (s along d, o out from the line, y up)."""

    def __init__(self, q, heading):
        self.q = np.array(q, float)
        self.d = np.array([np.sin(heading), np.cos(heading)])
        self.n = np.array([np.cos(heading), -np.sin(heading)])

    def at(self, s, o):
        p = self.q + s * self.d + o * self.n
        return p[0], p[1]

    def local(self, x, z):
        dx, dz = x - self.q[0], z - self.q[1]
        return dx * self.d[0] + dz * self.d[1], dx * self.n[0] + dz * self.n[1]


class Canvas(Tones):
    """Tones with a depth for each pixel, so that surfaces may be laid in any order."""

    def __init__(self):
        super().__init__()
        self.z = np.full((N, N), np.inf)

    def lay_at(self, on, t, name, step):
        m = on & (t < self.z)
        self.put(m, name, step)
        self.z = np.where(m, t, self.z)
        return m

    def dot_at(self, x, y, t, name, step):
        x, y = int(np.floor(x)), int(np.floor(y))
        if 0 <= x < N and 0 <= y < N and t < self.z[y, x]:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)
            self.z[y, x] = t


# ---- light: the plaza's lamps and the lit windows, in world space, so that each lights only what is near it

def warmth(lights, x, y, z):
    """The lamp and window light at world places (arrays): sum of b * exp(-(r / reach)^2) over lights (x, y, z, reach, b)."""
    w = np.zeros(np.shape(x))
    for lx, ly, lz, reach, b in lights:
        w = w + b * np.exp(-((x - lx) ** 2 + (y - ly) ** 2 * 1.6 + (z - lz) ** 2) / reach ** 2)
    return w


def stone_tone(T, on, t, base, w):
    """Lay paving: slate where no light reaches, mauve at the edge of a lamp's or window's light, warm tan in it."""
    w = np.clip(w, 0, 2.0)
    cold = on & (w < 0.22)
    mid = on & (w >= 0.22) & (w < 0.55)
    hot = on & (w >= 0.55)
    T.lay_at(cold, t, 'nm_sf_stone', whole(base, 2))
    T.lay_at(mid, t, 'nm_sf_stone_rose', whole(base + 0.3 + 1.2 * w, 2))
    T.lay_at(hot, t, 'nm_sf_stone_warm', whole(base + 0.1 + 1.6 * w, 2))


# ---- the houses: adobe fronts traced from their measures in metres

def parapet(a, length, top, round_r=0.4, seed=0):
    """The height of a parapet's top along a front of `length` m: level at `top`, rounding down at both ends, wavering a few centimetres as hand plaster does."""
    e = np.clip(np.minimum(a, length - a), 0, round_r)
    drop = round_r - np.sqrt(np.clip(round_r ** 2 - (round_r - e) ** 2, 0, None))
    wav = 0.05 * (vn(a * 3.0, 0 * a, 1.0, seed) - 0.5)
    return top - drop + wav


def house(T, cam, S, H, lights):
    """One adobe front from its measures H: s0, s1 (along the plaza's side), e (set back from the line), top (parapet height); its windows, door, vigas and the parapet's coping.
    Returns its wall's mask."""
    s0, s1, e, top = H['s0'], H['s1'], H['e'], H['top']
    L = s1 - s0
    p0 = S.at(s0, -e)
    t, a, y = cam.wall(p0, S.d)
    x, z = cam.rx * t, t
    ok = (t > 0) & np.isfinite(t)
    ptop = parapet(a, L, top, seed=H.get('seed', 0))
    wallm = ok & (a >= 0) & (a <= L) & (y >= 0) & (y <= ptop)
    capm = ok & (a >= 0.06) & (a <= L - 0.06) & (y > ptop) & (y <= ptop + H.get('cap', 0.16) - 0.12 * np.clip(0.3 - np.minimum(a, L - a), 0, 0.3) / 0.3)
    w = warmth(lights, x, y, z)
    base = H.get('lit', 2.6) + 0.35 * (vn(a * 2.2, y * 2.2, 1.0, 5 + H.get('seed', 0)) - 0.5) + 0.25 * np.clip((y - top + 0.5) / 0.5, 0, 1)
    shade = np.zeros_like(base)
    if 'portal' in H:
        P = H['portal']
        shade = np.where((a >= P['a0'] - s0) & (a <= P['a1'] - s0) & (y < P['beam'][1] + 0.05), H.get('under', 0.9), 0.0)
    T.lay_at(wallm, t, 'nm_adobe', whole(base - shade + 2.2 * np.clip(w, 0, 1.4), 2))
    # the coping: the parapet's rounded top catching the sky, a step paler than the wall
    T.lay_at(capm, t, 'nm_adobe', whole(base + 0.9 + 1.6 * np.clip(w, 0, 1.2), 2))
    # openings: windows and the door, deep set; each pixel's ray goes on through the opening to the glass (or door) set `deep` m back, or meets the jamb, the sill or the lintel
    for kind, wa, wb, wy0, wy1 in H.get('openings', []):
        deep = (0.38 if wy0 < 3 else 0.18) if kind == 'window' else 0.22
        hole = wallm & (T.z == t) & (a >= wa - s0) & (a <= wb - s0) & (y >= wy0) & (y <= wy1)
        t2, a2, y2 = cam.wall(S.at(s0, -e - deep), S.d)
        x2 = cam.rx * t2
        far_jamb = hole & (a2 > wb - s0)
        sill = hole & ~far_jamb & (y2 < wy0)
        lintel = hole & ~far_jamb & (y2 > wy1)
        glass = hole & ~far_jamb & ~sill & ~lintel
        T.z = np.where(hole, np.inf, T.z)     # the opening replaces the wall there
        if kind == 'window':
            # the glass lit from inside: warm, a little brighter low in the middle, a darker edge of curtain at the near side
            u = np.clip((a2 - (wa - s0)) / max(0.1, wb - wa), 0, 1)
            v = np.clip((y2 - wy0) / max(0.1, wy1 - wy0), 0, 1)
            st = H.get('glow', 4.8) + 0.8 * (1 - v) - 1.2 * (u < 0.16)
            T.lay_at(glass, t2, 'nm_lamp', whole(st, 2))
            if H.get('bar') and (wb - wa) > 1.2:
                # one upright sash bar in the middle, no level bar: never a cross
                mid = (wa + wb) / 2 - s0
                T.lay_at(glass & (np.abs(a2 - mid) < 0.05 + 0.5 / cam.f * t2), t2 - 0.01, 'nm_sf_wood', 2.0)
        else:
            col = H.get('door_ramp', 'nm_turquoise')
            u = a2 - (wa - s0)
            seam = (np.floor(u / 0.3) != np.floor((u - 0.5 * t2 / cam.f) / 0.3)) & (u > 0.2) & (u < (wb - wa) - 0.2)
            st = H.get('door_lit', 2.6) + 1.2 * np.clip(warmth(lights, x2, y2, t2), 0, 1) - 0.8 * seam
            T.lay_at(glass, t2, col, whole(st, 2))
            # an iron latch on the board second from the far side, at hand height
            lat = glass & (np.abs(u - ((wb - wa) - 0.32)) < 0.5 * t2 / cam.f + 0.02) & (np.abs(y2 - 1.05) < 0.6 * t2 / cam.f + 0.02)
            T.lay_at(lat, t2 - 0.01, 'nm_steel', 0.8)
        # the far jamb faces us: adobe lit warm by the room's light; the sill: lit adobe on a window, a worn wooden threshold on the door; the lintel's underside dark wood
        T.lay_at(far_jamb, t, 'nm_adobe', whole(3.4 + 1.2 * (kind == 'window'), 2))
        if kind == 'window':
            T.lay_at(sill, t, 'nm_adobe', 4.2)
        else:
            T.lay_at(sill, t, 'nm_sf_wood', 3.0)
        T.lay_at(lintel, t, 'nm_sf_wood', 1.5)
        # the outer lintel: a dark beam over the opening
        if wb - wa >= 1.4:
            lin = ok & (a >= wa - s0 - 0.12) & (a <= wb - s0 + 0.12) & (y > wy1) & (y <= wy1 + 0.2)
            T.lay_at(lin, t - 0.02, 'nm_sf_wood', whole(3.4 + 1.5 * np.clip(w, 0, 1), 2))
    # vigas: the round ends of the roof beams just under the parapet, evenly spaced; lit on their upper side by the sky, and warmed by lamps and windows near
    if 'vigas' in H:
        vy, step_s = H['vigas']
        n_v = int((L - 0.6) // step_s) + 1
        off = (L - (n_v - 1) * step_s) / 2
        for i in range(n_v):
            s = s0 + off + i * step_s
            vx, vz = S.at(s, -e + 0.28)
            c, r, tt = cam.col(vx, vz), cam.row(vy, vz), vz
            per = cam.f / tt
            wv = float(warmth(lights, vx, vy, vz))
            hi = 5.4 + 1.4 * min(wv, 1.2)
            if per >= 6.5:
                for dx, dy, st in ((0, 0, hi), (1, 0, hi - 0.8), (0, 1, hi - 1.4), (1, 1, hi - 2.2)):
                    T.dot_at(c - 0.5 + dx, r - 0.5 + dy, tt, 'nm_sf_wood', st)
            else:
                # one lit pixel of the beam's end over one of its own shadow on the wall
                T.dot_at(c, r, tt, 'nm_sf_wood', hi + 0.8)
                T.dot_at(c, r + 1, tt, 'nm_adobe', 1.8)
    return wallm


def portal(T, cam, S, H, lights):
    """A portal along the front: a level beam resting on the corbels (zapatas) of evenly spaced wooden posts, its roof's edge and coping above, the ceiling of latillas seen from below, the
    flagstones under it. The beam ends just past the outer corbels; nothing stands above a post but the beam."""
    P = H['portal']
    e = H['e']
    out = P['out']
    b0, b1 = P['beam']
    # posts at even spacing between a0 and a1
    k = P['posts']
    ps = [P['a0'] + P['inset'] + i * (P['a1'] - P['a0'] - 2 * P['inset']) / (k - 1) for i in range(k)]
    corbel = P['corbel']
    beam_a0, beam_a1 = ps[0] - corbel - 0.08, ps[-1] + corbel + 0.08
    pf = S.at(0, -e + out)
    t, a, y = cam.wall(pf, S.d)
    x, z = cam.rx * t, t
    ok = (t > 0) & np.isfinite(t)
    w = warmth(lights, x, y, z)
    # the ceiling, seen from below between the wall and the beam
    tc, xc, zc = cam.flat(b0)
    sc, oc = S.local(xc, zc)
    ceil = np.isfinite(tc) & (sc >= beam_a0) & (sc <= beam_a1) & (oc >= -e) & (oc <= -e + out)
    latilla = (np.floor(sc / 0.42) % 2 == 0)
    T.lay_at(ceil, tc, 'nm_sf_wood', whole(1.0 + 0.5 * latilla + 1.4 * np.clip(warmth(lights, xc, b0, zc), 0, 1), 2))
    # the beam, the roof's edge over it, and its coping on top
    beam = ok & (a >= beam_a0) & (a <= beam_a1) & (y >= b0) & (y <= b1)
    T.lay_at(beam, t, 'nm_sf_wood', whole(3.0 + 0.6 * (y > b1 - 0.08) + 1.2 * np.clip(w, 0, 1), 2))
    edge = ok & (a >= beam_a0 - 0.05) & (a <= beam_a1 + 0.05) & (y > b1) & (y <= b1 + P['edge'])
    T.lay_at(edge, t, 'nm_adobe', whole(2.4 + 1.6 * np.clip(w, 0, 1), 2))
    capm = ok & (a >= beam_a0) & (a <= beam_a1) & (y > b1 + P['edge']) & (y <= b1 + P['edge'] + 0.12)
    T.lay_at(capm, t, 'nm_adobe', whole(3.3 + 1.6 * np.clip(w, 0, 1), 2))
    # posts and corbels, a little behind the beam's face
    tp, ap, yp = cam.wall(S.at(0, -e + out - 0.06), S.d)
    xp = cam.rx * tp
    wp = warmth(lights, xp, yp, tp)
    for c in ps:
        half = P['post'] / 2
        post = (tp > 0) & (np.abs(ap - c) <= half) & (yp >= 0) & (yp < b0 - P['zap'])
        lit_side = ap < c                      # the side toward the afterglow behind us is a step lighter
        T.lay_at(post, tp, 'nm_sf_wood', whole(4.0 + 0.8 * lit_side + 1.4 * np.clip(wp, 0, 1), 2))
        # the corbel: a block wider than the post, its lower ends rounded up
        da = np.abs(ap - c)
        low = b0 - P['zap'] + P['zap'] * 0.75 * np.clip((da - half) / max(0.01, corbel - half), 0, 1) ** 2
        zap = (tp > 0) & (da <= corbel) & (yp >= low) & (yp < b0)
        T.lay_at(zap, tp, 'nm_sf_wood', whole(4.6 + 1.2 * np.clip(wp, 0, 1), 2))
    return ps, (beam_a0, beam_a1)




# ---- the plaza: flagstones along the portales, a strip of lawn behind a low adobe wall, the paved forecourt

def ground(T, cam, S, lights, P):
    """The plaza's ground from the horizon down, in bands out from the fronts: flagstones (to o = walk), the lawn, then flagstones again to us; the flags' joints only where near enough to
    show them; warm pools where lamps and windows reach. Returns the low wall's band (o, height) for `low_wall`."""
    t, x, z = cam.flat(0.0)
    on = np.isfinite(t) & (YY + 0.5 > cam.h)
    zz = np.where(on, t, 1e4)
    sl, ol = S.local(x, z)
    w = warmth(lights, x, 0 * x, z)
    w0, w1 = P['lawn']
    per = cam.f / zz
    far = 0.3 * np.clip(np.log(zz / 4.0) / np.log(6.0), 0, 1)
    # flagstones: courses 0.5 m deep along the fronts, each course's flags 0.7 m long, offset by half a flag; a joint is a darker line one pixel wide where the flags are big enough
    course = np.floor(ol / 0.5)
    u = sl / 0.7 + 0.5 * (course % 2)
    jo = np.abs(ol / 0.5 - np.round(ol / 0.5)) * 0.5 * per < 0.5
    ju = np.abs(u - np.round(u)) * 0.7 * per < 0.5
    joint = (jo | ju) & (per >= 8.0)
    flag = 0.25 * (vn(np.floor(u), course, 1.0, 23) - 0.5) * (per >= 5.5)
    stone = on & ((ol < w0) | (ol > w1))
    stone_tone(T, stone, zz, P['stone'] + far + flag - 0.5 * joint, w)
    lawn = on & (ol >= w0) & (ol <= w1)
    tex = vn(x * 3.0, z * 3.0, 1.0, 29)
    T.lay_at(lawn, zz, 'nm_sf_lawn', whole(P['lawn_lit'] + 0.6 * (tex - 0.5) + far + 2.6 * np.clip(w, 0, 1.2), 4))
    return on


def low_wall(T, cam, S, o, height, s0, s1, lights):
    """A low adobe wall round the lawn, facing us; its rounded top a step paler."""
    t, a, y = cam.wall(S.at(0, o), S.d)
    ok = (t > 0) & np.isfinite(t)
    x = cam.rx * t
    w = warmth(lights, x, y, t)
    body = ok & (a >= s0) & (a <= s1) & (y >= 0) & (y <= height)
    top = body & (y > height - 0.09)
    base = 2.5 + 0.3 * (vn(a * 2.0, y * 2.0, 1.0, 31) - 0.5)
    T.lay_at(body, t, 'nm_adobe', whole(base + 0.8 * top + 2.4 * np.clip(w, 0, 1.3), 2))


# ---- gold cottonwoods on the lawn, lit from below by the lamps and the windows

TREE = [(0.0, 5.4, 1.8), (-1.2, 4.4, 1.3), (1.1, 4.6, 1.4), (-0.4, 6.9, 1.4), (0.7, 6.6, 1.3), (-1.7, 5.7, 0.9), (1.7, 5.9, 0.9)]


def tree(T, cam, S, s, o, scale, lights, seed, clip=None):
    """A cottonwood at (s, o): a dark trunk forking into two limbs, and a crown of several rounded masses of gold leaves with a ragged edge and a few gaps of sky; the leaves dim olive gold
    where only the sky lights them, bright gold low down where a lamp or window reaches."""
    x0, z0 = S.at(s, o)
    f = cam.f
    per = f / z0
    c0 = cam.col(x0, z0)
    # the world place of each pixel on the tree's upright plane facing us
    xw = (XX + 0.5 - cam.cx) * z0 / f
    yw = cam.eye + (cam.h - (YY + 0.5)) * z0 / f
    dx = (xw - x0) / scale
    yy = yw / scale
    # the trunk and two limbs (a fork, never a cross)
    half = max(0.5 / per, 0.17)
    trunk = (np.abs(dx) <= half) & (yy >= 0) & (yy <= 3.4)
    limb_l = (yy > 2.6) & (yy < 4.6) & (np.abs(dx + 0.55 * (yy - 2.6)) <= half * 0.8)
    limb_r = (yy > 2.9) & (yy < 4.8) & (np.abs(dx - 0.5 * (yy - 2.9)) <= half * 0.8)
    wood = trunk | limb_l | limb_r
    w = warmth(lights, xw, yw, np.full((N, N), z0))
    if clip is not None:
        wood &= clip
    T.lay_at(wood, z0 + 0.3, 'nm_sf_wood', whole(1.6 + 0.6 * (dx < 0) + 1.6 * np.clip(w, 0, 1), 2))
    # the crown
    field = np.full((N, N), -9.0)
    for bx, by, br in TREE:
        d = np.sqrt((dx - bx) ** 2 + ((yy - by) * 1.12) ** 2) / br
        field = np.maximum(field, 1 - d)
    rag = vn(XX / max(1.2, 0.35 * per), YY / max(1.2, 0.35 * per), 1.0, seed)
    crown = (field + 0.32 * (rag - 0.5) > 0.02) & (yy > 2.8)
    if clip is not None:
        crown &= clip
    # each mass rounder in the middle, darker at its rim and where it sinks behind its neighbour; the leaves in small clumps
    leaf = 0.6 * vn(XX / 1.3, YY / 1.3, 1.0, seed + 3) + 0.4 * vn(XX / 3.0, YY / 2.4, 1.0, seed + 5)
    hi = np.clip(field, 0, 0.6) / 0.6
    low = np.clip((4.6 - yy) / 1.8, 0, 1)                # the crown's underside, nearest the lamps, warmest
    st = 3.6 + 1.4 * hi + 1.8 * (leaf - 0.5) + 1.4 * low + 2.2 * np.clip(w, 0, 1.2) - 0.8 * (field < 0.1)
    # the farther crown a little dimmer, so that two crowns that overlap stay apart
    st = st - 0.12 * (z0 - 10.0)
    T.lay_at(crown, z0, 'nm_cottonwood', whole(st, 2))
    return c0


# ---- the plaza's lamps: plain posts with a lantern on top, no arms

def lamp(T, cam, S, s, o, height=3.1):
    x, z = S.at(s, o)
    per = cam.f / z
    c = int(np.floor(cam.col(x, z)))
    r0, r1 = cam.row(height, z), cam.row(0.0, z)
    for r in range(int(np.floor(r0)) + 1, int(np.floor(r1)) + 1):
        T.dot_at(c, r, z, 'nm_steel', 1.4)
    # the lantern: three wide and two high when near, one pixel far off; a dark cap over it
    hw = 1 if per >= 7 else 0
    hh = 2 if per >= 5 else 1
    top = int(np.floor(r0)) - hh + 1
    for j in range(hh):
        for i in range(-hw, hw + 1):
            T.dot_at(c + i, top + j, z - 0.01, 'nm_lamp', 8.4 - 0.8 * j - 0.8 * abs(i))
    T.dot_at(c, top - 1, z - 0.01, 'nm_steel', 2.0)
    return (x, height, z)


# ---- the guitarist: a plain modern person on the bench, the head turned three-quarters toward the lamp and the guitar's neck and looking down at it, playing an acoustic guitar held across the lap: its body on the right thigh, its neck slanting up to the left hand.
# Drawn by hand in three layers: the person, the guitar over them, then the hands and sleeves in two strumming poses (the right hand down across the strings, then up).
# h hair (a soft cap), s skin in mid-tone, S skin lit warm by the lamp on our right, E the one eye seen, N the nose's lit edge, j jacket, J its lit front, k its shade and sleeves, d jeans, D their lit fold, f shoe;
# g the guitar's rim, G its spruce top, o the sound hole, n the neck, t the headstock (plain, no crossbar); L the left hand on the neck, R the right hand strumming

GUITARIST = {
    # art: at 11.2 px a metre, seated 15 rows (the head's top 1.3 m up; standing, 1.7 m would be 19 rows); the bench's seat 0.45 m on row 50; the guitar 1 m long, 11 px
    True: {
        'body': ['....hhh.........',
                 '...hhhhh........',
                 '...hsSSS........',
                 '...hsSES........',
                 '....sSSN........',
                 '..kjjsjjk.......',
                 '.kjjjJjjjk......',
                 'kkjjjJjjjkkk....',
                 'kkjjjJjjjjkk....',
                 'kkjjjjjjjjk.....',
                 '.kjjjjjjjk......',
                 '.ddddDdddd......',
                 '.dDdd.dDdd......',
                 '..dd...dd.......',
                 '.fff..fff.......'],
        'guitar': [                   '................',
                   '................',
                   '................',
                   '................',
                   '..............tt',
                   '............nnt.',
                   '..........nn....',
                   '........nn......',
                   '.....gGn........',
                   '...gGGGg........',
                   '.gGGoGg.........',
                   'gGGGGGg.........',
                   'gGGGGg..........',
                   '.gggg...........',
                   '................'],
        'hands': [['................', '................', '................', '................', '................',
                   '................', '............L...', '................', '................', 'k...............',
                   'kk..............', 'kkR.............', '................', '................', '................'],
                  ['................', '................', '................', '................', '................',
                   '................', '............L...', '................', 'k...............', 'kk..............',
                   'kkR.............', '................', '................', '................', '................']],
        'head_rows': 5,
    },
    # face: at 8 px a metre, seated 11 rows; the guitar 8 px
    False: {
        'body': ['...hhh......',
                 '..hhSSS.....',
                 '..hsSEN.....',
                 '...sSS......',
                 '.kjjsjk.....',
                 'kjjJjjkk....',
                 'kjjJjjjk....',
                 'kjjjjjk.....',
                 '.dddDdd.....',
                 '..d..d......',
                 '.ff.ff......'],
        'guitar': ['............',
                   '............',
                   '..........t.',
                   '........nnt.',
                   '......nn....',
                   '...gGn......',
                   '.gGoGg......',
                   'gGGGg.......',
                   '.ggg........',
                   '............',
                   '............'],
        'hands': [['............', '............', '............', '............', '........L...',
                   '............', 'k...........', 'kR..........', '............', '............', '............'],
                  ['............', '............', '............', '............', '........L...',
                   'k...........', 'kR..........', '............', '............', '............', '............']],
        'head_rows': 4,
    },
}


def guitarist_ink(skin, hair, coat, legs, lit=0.0):
    """A legend for the guitarist, lit a little from the lamp at their right (our left)."""
    return dict(h=('nm_hair', hair), s=('nm_skin', skin + lit), S=('nm_skin', skin + 1.2 + lit), E=('nm_hair', 1.6), N=('nm_skin', skin + 2.0 + lit),
                j=(coat[0], coat[1] + lit), J=(coat[0], coat[1] + 1.0 + lit), k=(coat[0], coat[1] - 1.0),
                d=(legs, 1.6), D=(legs, 2.6), f=('nm_steel', 0.8),
                g=('nm_sf_guitar', 3.2), G=('nm_sf_guitar', 6.4 + lit), o=('nm_sf_guitar', 0.4), n=('nm_sf_guitar', 5.2), t=('nm_sf_guitar', 3.6),
                L=('nm_skin', skin + 0.6), R=('nm_skin', skin + 1.4 + lit))


def guitarist(T, sprite, left, foot, depth, ink, strum, sway):
    """The guitarist at pose: strum 0 or 1 (the right hand down or up), sway 0 or 1 (the head and shoulders leaning one pixel toward the neck)."""
    rows = len(sprite['body'])
    top = foot - rows + 1
    for k, layer in enumerate((sprite['body'], sprite['guitar'], sprite['hands'][strum])):
        for j, row in enumerate(layer):
            dx = sway if (layer is sprite['body'] and j < sprite['head_rows']) else 0
            for i, ch in enumerate(row):
                if ch in ink:
                    name, st = ink[ch]
                    T.dot_at(left + i + dx + 0.5, top + j + 0.5, depth - 0.001 * k, name, st)
    return top


def bench(T, cam, x0, x1, z, lights):
    """A plain wooden bench facing us: a seat of two boards 0.45 m up, a back board, and a leg at each end; lit by the lamp near it."""
    c0, c1 = int(np.floor(cam.col(x0, z))), int(np.floor(cam.col(x1, z)))
    seat = int(np.floor(cam.row(0.45, z)))
    back0, back1 = int(np.floor(cam.row(0.88, z))), int(np.floor(cam.row(0.72, z)))
    floor = int(np.floor(cam.row(0.0, z)))
    for c in range(c0, c1 + 1):
        xw = (c + 0.5 - cam.cx) * z / cam.f
        w = float(np.clip(warmth(lights, np.array(xw), np.array(0.5), np.array(z)), 0, 1.2))
        T.dot_at(c, seat, z, 'nm_sf_wood', 4.6 + 1.6 * w)
        T.dot_at(c, seat + 1, z, 'nm_sf_wood', 2.6 + 1.0 * w)
        for r in range(back0, back1 + 1):
            T.dot_at(c, r, z + 0.4, 'nm_sf_wood', 3.6 + 1.2 * w - 0.6 * (r == back1))
    for c in (c0, c1):
        for r in range(seat + 2, floor + 1):
            T.dot_at(c, r, z, 'nm_sf_wood', 2.0)
        for r in range(back1 + 1, seat):
            T.dot_at(c, r, z + 0.4, 'nm_sf_wood', 2.4)


# ---- the pinon smoke: one thread from the chimney, dense at its mouth, widening and leaning as it climbs, drifting slowly up

def smoke(T, P, p, src):
    x0, y0 = src
    lean = P['smoke_lean']
    h = np.clip(y0 - (YY + 0.5), 0, None)
    centre = x0 + lean * h ** 1.25 / 6.0
    width = 0.7 + 0.11 * h
    u = (XX + 0.5 - centre) / width
    q = p / BEATS
    rise = P['smoke_rise']
    n1 = vn(XX / 2.2, (YY + rise * p) / 2.4, 1.0, 61)
    n2 = vn(XX / 2.2, (YY + rise * (p - BEATS)) / 2.4, 1.0, 61)
    tex = n1 * (1 - q) + n2 * q
    dens = np.exp(-u * u) * np.clip(1.15 - h / P['smoke_reach'], 0, 1) * (0.55 + 0.9 * tex)
    on = (YY + 0.5 < y0) & (dens > 0.34) & (T.z > 1e5)
    if 'smoke_box' in P:
        bx0, bx1 = P['smoke_box']
        on &= (XX >= bx0) & (XX <= bx1)
    T.put(on, 'nm_sf_smoke', whole(2.0 + 1.6 * np.clip(dens, 0, 1.2), 2))


# ---- the plan of each version (metres along the plaza's side from Q; heights in metres)

def houses_plan(art):
    """Fronts along the plaza's side, receding to the right: a two-storey building at the near left (its upper storey set back, the smoking chimney on it) with a long portal along its
    lower storey, a one-storey house with a turquoise door, a low wall, a far building with a second portal, and one more beyond."""
    return [
        dict(name='near_up', s0=-1.0, s1=5.2, e=2.8, top=5.9, seed=3, lit=2.4,
             openings=[('window', 2.2, 3.0, 4.3, 5.0)], chimney=(3.4, 4.1, 6.7) if art else (0.2, 0.9, 6.7)),
        dict(name='near', s0=-3.0, s1=7.0, e=0.0, top=3.3, seed=1, lit=2.6, under=1.6,
             openings=[('window', 0.4, 1.5, 0.95, 2.0), ('door', 3.1, 4.0, 0.0, 2.1), ('window', 4.9, 6.0, 0.95, 2.0)],
             door_ramp='nm_cloth_red',
             portal=dict(a0=-2.6, a1=6.6, inset=0.3, posts=5, out=2.1, beam=(2.4, 2.65), edge=0.2, post=0.26, corbel=0.5, zap=0.24)),
        dict(name='door', s0=7.0, s1=13.6, e=0.5, top=3.5, seed=2, lit=2.5,
             openings=[('window', 8.0, 9.2, 0.9, 1.95), ('door', 11.0, 12.05, 0.0, 2.1)], vigas=(2.85, 0.75)),
        dict(name='wall', s0=13.6, s1=16.0, e=0.3, top=1.45, seed=4, lit=2.5),
        dict(name='far', s0=16.0, s1=27.0, e=0.0, top=3.2, seed=5, lit=2.4, under=1.4,
             openings=[('window', 17.6, 18.8, 1.0, 1.9), ('door', 20.6, 21.6, 0.0, 2.1), ('window', 23.4, 24.6, 1.0, 1.9)], door_ramp='nm_fabric_blue',
             portal=dict(a0=16.4, a1=26.6, inset=0.3, posts=5, out=2.0, beam=(2.3, 2.55), edge=0.18, post=0.26, corbel=0.5, zap=0.24)),
        dict(name='farther', s0=27.0, s1=36.0, e=0.6, top=3.4, seed=6, lit=2.3,
             openings=[('window', 29.0, 30.2, 1.0, 1.9), ('window', 32.0, 33.2, 1.0, 1.9)], vigas=(2.8, 0.75)),
    ]


PLAN = {
    True: dict(
        cam=(56.0, 36), street=((-6.0, 8.5), np.radians(58)),
        sky=[(0, 0.8), (10, 1.8), (22, 3.0), (30, 4.0), (36, 4.8)], glow_band=(20, 36, 1.6, 3.0),
        stars=[(4, 3, 8.4), (24, 2, 8.0), (36, 4, 7.4), (30, 13, 7.2), (14, 6, 7.6)],
        stone=3.0, lawn=(2.6, 5.3), lawn_lit=4.2, wall_h=0.36,
        trees=[(9.3, 3.8, 0.6, 41), (14.6, 3.4, 0.85, 43)],
        lamps=[(12.0, 2.4)],
        smoke_lean=0.6, smoke_rise=0.45, smoke_reach=24.0,
        bench=(-1.15, 0.55, 5.2), gtr=(-0.75, 5.0), bench_lamp=(0.8, 5.6),
        sprites=GUITARIST[True]),
    False: dict(
        cam=(40.0, 48), street=((-6.0, 8.5), np.radians(58)),
        sky=[(0, 0.8), (12, 1.9), (26, 3.0), (40, 4.2), (48, 5.0)], glow_band=(34, 48, 1.6, 3.0),
        stars=[(3, 4, 8.6), (8, 13, 7.6), (14, 1, 7.6), (50, 2, 7.8), (60, 9, 8.4)],
        stone=3.0, lawn=(2.6, 5.3), lawn_lit=4.2, wall_h=0.36,
        trees=[(9.4, 3.6, 1.0, 41), (17.5, 3.6, 0.95, 43), (25.0, 3.6, 0.9, 47)],
        lamps=[(14.4, 2.4)],
        smoke_lean=-0.35, smoke_rise=0.45, smoke_reach=30.0, smoke_box=(0, 9),
        bench=(-1.15, 0.55, 5.2), gtr=(-0.75, 5.0), bench_lamp=(0.8, 5.6),
        sprites=GUITARIST[False]),
}


def chimney(T, cam, S, H, lights):
    """A rounded adobe chimney standing on the upper storey's parapet, its top a step paler."""
    a0, a1, top = H['chimney']
    t, a, y = cam.wall(S.at(0, -H['e'] - 0.15), S.d)
    ok = (t > 0) & np.isfinite(t)
    mid, half = (a0 + a1) / 2, (a1 - a0) / 2
    rtop = top - 0.25 * np.clip(np.abs(a - mid) / half, 0, 1) ** 3
    on = ok & (np.abs(a - mid) <= half) & (y >= H['top'] - 0.2) & (y <= rtop)
    T.lay_at(on, t, 'nm_adobe', whole(2.7 + 0.5 * (a < mid) + 0.8 * (y > rtop - 0.1), 2))
    return cam.col(*S.at(mid, -H['e'] - 0.15)), cam.row(top, S.at(mid, -H['e'] - 0.15)[1])


def afterglow(T, band):
    """A little afterglow low in the east: the earth's shadow over the mountains and a faint rose band above it (the light of the sun set behind us), laid over the dusk rows from row r0 to
    the horizon, on the sunset ramp's violet rose steps."""
    r0, r1, lo, hi = band
    q = np.clip((YY + 0.5 - r0) / (r1 - r0), 0, 1)
    rose = np.sin(np.pi * np.clip(q * 0.62, 0, 1)) ** 1.2
    on = (YY + 0.5 >= r0) & (YY + 0.5 <= r1) & (rose > 0.25)
    T.put(on, 'nm_sunset', whole(lo + (hi - lo) * rose, 4))


def scene(art, p=0):
    P = PLAN[art]
    cam = Cam(*P['cam'])
    S = Street(*P['street'])
    T = Canvas()
    sky(T, P['sky'])
    afterglow(T, P['glow_band'])
    T.z[:] = 1e9
    stars(T, P['stars'])
    plan = houses_plan(art)
    # every light's place first, so that each falls on what is near it: the lamps (steady), the lit windows
    lights = []
    for s_, o_ in P['lamps']:
        lx, lz = S.at(s_, o_)
        lights.append((lx, 1.6, lz, 2.4, 1.0))
    bx_, bz_ = P['bench_lamp']
    lights.append((bx_, 1.6, bz_, 2.0, 0.9))
    for H in plan:
        for kind, wa, wb, wy0, wy1 in H.get('openings', []):
            if kind == 'window':
                wx, wz = S.at((wa + wb) / 2, -H['e'] + 0.4)
                lights.append((wx, (wy0 + wy1) / 2 - 0.4, wz, 1.2, 0.75))
    ground(T, cam, S, lights, P)
    for H in plan:
        house(T, cam, S, H, lights)
        if 'portal' in H:
            portal(T, cam, S, H, lights)
        if 'chimney' in H:
            src = chimney(T, cam, S, H, lights)
    low_wall(T, cam, S, P['lawn'][1], P['wall_h'], -12.0, 40.0, lights)
    for s_, o_, sc_, seed in P['trees']:
        tree(T, cam, S, s_, o_, sc_, lights, seed, clip=None if art else ~((XX >= 18) & (XX <= 44) & (YY <= 23)))
    for s_, o_ in P['lamps']:
        lamp(T, cam, S, s_, o_)
    smoke(T, P, p, src)
    # the lamp by the bench, the bench, and the guitarist on it
    lamp_at(T, cam, bx_, bz_)
    b0, b1, bz = P['bench']
    bench(T, cam, b0, b1, bz, lights)
    gx, gz = P['gtr']
    ink = guitarist_ink(3.8, 0.6, ('nm_cloth_green', 2.6), 'nm_denim', lit=0.4)
    foot = int(np.floor(cam.row(0.0, gz)))
    left = int(np.floor(cam.col(gx, gz)))
    guitarist(T, P['sprites'], left, foot, gz, ink, strum_at(p), sway_at(p))
    uncross(T)
    return T


def lamp_at(T, cam, x, z, height=3.1):
    """A lamp post by the bench, placed in the world directly (not along the plaza's side)."""
    class _S:
        def at(self, s, o):
            return x, z
    lamp(T, cam, _S(), 0, 0, height)


def strum_at(p):
    """The right hand: down on each beat, up between."""
    return p % 2


def sway_at(p):
    """The head and shoulders lean one pixel toward the guitar's neck for four poses in eight: a slow sway with the music."""
    return 1 if (p // 4) % 2 else 0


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'portales')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    skies = {'santa fe blue hour': [(y, pk.shade('nm_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
