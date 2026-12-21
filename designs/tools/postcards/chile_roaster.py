"""chile-roaster: a wire drum of green chiles tumbles over a roaring gas flame at a market stall on a clear cold October morning, sparks rising, sacks waiting, a short queue breathing in the smoke; New Mexico, on a 64x64 LED panel.

The picture. A market stall on a clear October morning in New Mexico, seen from under its canopy. The canopy's front valance, plain marigold fabric in the sun with a scalloped hem, runs across
the top of the picture; behind it the fabric's underside in its own warm shade, two roof struts running back to its far edge and the back valance hanging there. Beyond the stall, out in the sun,
the market goes on: a lot of tan dirt, other stalls under plain tent roofs of blue, lilac, gold and red with their fronts in deep cool shade, a low adobe wall behind them, a cottonwood's gold crown
and the turquoise sky. Under the canopy a chile roaster: a cylinder of steel mesh lying on its side and turned a little toward us, its near end an ellipse (a steel plate with a lit rim and the hub
where the crank's axle enters), its far end smaller and rounded; sparse wires slant across it all one way, and between them green chiles heap in its lower half, some blistered black-green, a few
tumbling over the top. It stands on an A of two legs at each end with a burner pipe between them and a sheet of blue gas flame tipped orange. A lazy curl of grey-white smoke rises from the drum. At
the near end the roaster, in a plain work shirt, jeans and heavy leather gloves, turns the crank. Burlap sacks of green chiles wait beside the roaster, plain and unmarked, two standing (one open,
one tied) and one lying. On the left a short queue of three people in plain coats waits its turn, facing the drum, their heads against the stalls' shaded fronts.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The drum turns all the while: the crank goes round twice, the mesh crawls along its helix and the chiles rise up the
wall and fall back through the air, darker and more blistered low down toward the flame. At frame 0 the flame roars and licks the drum's belly; over the next poses it falls back to a steady blue
burn, a few slow sparks rising from the drum's left end, and the thick smoke it raised drifts left under the canopy to the queue. When it reaches them they lean in with their chins up and breathe
in together, once, then settle back; the flame rises again over six poses to roar at the join.

The face. The sky holds the clock; the canopy's front valance starts on row 28, below the clock's box, and everything else lies below it, so nothing beside the clock changes; the cottonwood
would stand behind the clock there and is left out. On the face the smoke cannot rise past row 30: it spreads level under the canopy toward the queue.

Light. Morning sun from the upper left, high: the canopy's valance is in the sun and its underside in shade, and it casts soft shade on the floor under the stall and on the people. The drum is
shaded round: a pale band along the upper third of its mesh, mid tones, a dark underside lit orange only while the flame roars; its near plate is lit on its upper rim. Everything throws a short
shadow on the dirt, where the flame warms a pool under the drum.

Scale (a person is 1.7 m). One pinhole camera per version, the eye 1.7 m up and level, so every adult's head stands on the horizon. The drum 1.0 m across, its axle 1.1 m up, its near end seen as an
ellipse 0.2 m in half width and its far end drawn at 0.88 of its size, the burner pipe 0.3 m up, the crank 0.22 m, each A's feet 0.3 m either side of its axle. The canopy's eave 3.4 m up with a 0.25 m
valance; the market's stalls 13-15 m away with roofs 2.5 m up, the adobe wall 26 m away and 1.4 m high. Art: f = 56, horizon on row 36; the canopy's front edge 2.65 m away (its valance on rows 0-6)
and its back edge 4.8 m (row 16); the drum 1.15 m long and 3.5 m away at 16 px a metre (16 rows across), the roaster 4.3 m away (22 rows), the queue 5 m (19 rows for the two tall ones, 16 for the
shorter), sacks 0.5-0.8 m. Face: f = 46, horizon on row 44; the canopy's front edge 3.78 m away (its valance on rows 28-31) and its back edge 7 m (row 35); the drum 1.3 m long and 4 m away at
11.5 px a metre (12 rows across), the roaster 18 rows, the queue 16 and 14.

Ramps (nm_*) and the helpers Tones, poly, uncross, inks, vn, ease, whole, colours, beat, curve, sky and Camera come from the series' opener, balloon_glow.py. New here: nm_roast_gas (the blue of a
gas flame's base), nm_roast_char (blistered, blackened chile skin), nm_roast_burlap (burlap sacks) and nm_roast_canopy (the canopy's plain marigold fabric). Helpers of
this design: `cottonwood`, `market`, `canopy`, `ground`, `shadows`, `Drum` (the mesh traced per pixel on a turning cylinder seen a little from its near end, the chiles inside as a rising heap of
distinct pods with a few tumbling over the top, the far end's hoop, the near end's plate and hub, the A legs, the burner pipe and its flames), `crank`, `roaster`, `queue`, `sacks`, `sparks` and `smoke` (a veil of soft puffs along a lazy curl, blown left once a loop)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chile-roaster'
FRAMES, SPEED = 48, 200
META = {"title": "Chile Roasting", "category": "creative",
        "description": "A wire drum of green chiles tumbles over a roaring gas flame at a market stall in New Mexico on a clear October morning, sparks rising, sacks waiting, "
                       "and a short queue leans in to breathe the smoke. #newmexico #chile #pixelart"}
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
    # ---- this design's own
    # the blue base of a gas flame: ink (0-2), blue (3-6), pale blue white (7-10)
    'nm_roast_gas': pk.make_ramp(['#0A1238', '#14287A', '#2050C0', '#3C84F0', '#8CC4FF', '#E8F6FF']),
    # blistered chile skin: black (0-2), charred olive brown (3-6), scorched tan (7-10)
    'nm_roast_char': pk.make_ramp(['#100E0C', '#221C14', '#3A3220', '#5A4E2C', '#7E7040', '#B0A468']),
    # burlap sacks: violet shade (0-2), brown (3-5), burlap tan in sun (6-8), pale (9-10)
    'nm_roast_burlap': pk.make_ramp(['#2A1E22', '#54402E', '#866840', '#B4925C', '#D8BC8A', '#F2E4C4']),
    # the canopy's plain marigold fabric: shade (0-3), marigold (4-7), sunlit pale (8-10)
    'nm_roast_canopy': pk.make_ramp(['#2E1E24', '#6A4228', '#B0702A', '#E09A34', '#F6C66A', '#FFEBC0']),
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




# ---- the story's clocks, in poses (32 a loop)

def flame_at(p):
    """The burner's strength: roaring at frame 0, falling back over several poses to a steady burn, rising again over six to roar at the join."""
    keys = [(0, 1.0), (4, 1.0), (6, 0.8), (8, 0.55), (10, 0.38), (12, 0.32), (24, 0.32), (26, 0.4), (28, 0.62), (30, 0.86), (32, 1.0)]
    return float(np.interp(p % BEATS, [k for k, _ in keys], [v for _, v in keys]))


def lean_at(p):
    """The queue leaning in to breathe the smoke: 0 standing, 1 half, 2 leaning in with the chin up."""
    return {20: 1, 21: 2, 22: 2, 23: 2, 24: 2, 25: 1}.get(p % BEATS, 0)


def mesh_shift(p):
    """The mesh crawls one pixel along its helix on odd poses: 16 a loop, a whole number of its period."""
    return (p % BEATS + 1) // 2


def pod_scroll(p):
    """The chiles rise one row up the drum's wall on even poses: 16 a loop, the field's own height."""
    return (p % BEATS) // 2


def crank_angle(p):
    """The crank goes round twice a loop."""
    return 2 * np.pi * 2 * (p % BEATS) / BEATS


# ---- the setting

def cottonwood(T, W, seed=81):
    """A cottonwood far off behind the market, its gold crown over the stalls' roofs: overlapping billows in an uneven envelope, each lit on its upper left, with ragged gaps of sky at the edges and
    a few dark limbs showing through; colour in drifts, never round balls."""
    cx, cy, rx, ry, n = W['x'], W['y'], W['rx'], W['ry'], W['billows']
    rng = np.random.default_rng(seed)
    crown = np.zeros((N, N), bool)
    tone = np.zeros((N, N))
    for _ in range(n):
        a = rng.uniform(0, 2 * np.pi)
        d = np.sqrt(rng.uniform(0, 1))
        bx, by = cx + rx * d * np.cos(a), cy + ry * d * np.sin(a)
        r = rng.uniform(2.2, 4.2)
        dx, dy = XX + 0.5 - bx, (YY + 0.5 - by) * 1.15
        inside = dx * dx + dy * dy < r * r
        lit = np.clip((-0.6 * dx - 0.8 * dy) / r, -1, 1)
        drift = 0.8 * (vn(bx, by, 6.0, seed + 3) - 0.5)
        tone = np.where(inside, 5.6 + 1.6 * lit + drift - 1.4 * np.clip((by - cy) / ry, 0, 1), tone)
        crown |= inside
    edge = ((XX + 0.5 - cx) / rx) ** 2 + ((YY + 0.5 - cy) / ry) ** 2
    holes = (vn(XX, YY, 1.8, seed + 5) > 0.72) & (edge > 0.35)
    crown &= ~holes
    T.put(crown, 'nm_cottonwood', whole(np.clip(tone, 1.5, 8.6), 2))
    for x0, y0, x1, y1 in W['limbs']:
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n):
            q = i / max(1, n - 1)
            x, y = int(round(x0 + (x1 - x0) * q)), int(round(y0 + (y1 - y0) * q))
            if 0 <= x < N and 0 <= y < N and crown[y, x] and tone[y, x] < 5.4:
                T.dot(x, y, 'nm_tan', 2.0)


def market(T, cam, M, seed=47):
    """The market beyond the stall, far off in the sun: a low adobe wall along the back of the lot, its coping lit, and in front of it other stalls under plain tent roofs, each a gable
    with a darker hem, their fronts deep in their own cool teal shade with a counter a little lighter. The people's heads stand against these fronts."""
    zw = M['wall_z']
    top, base = cam.row(M['wall_h'], zw), cam.row(0.0, zw)
    wall = (YY + 0.5 >= top) & (YY + 0.5 < base + 0.5)
    T.put(wall, 'nm_adobe', whole(6.0 + 0.6 * (vn(XX / 4.0, YY / 2.0, 1.0, seed) - 0.5), 2))
    T.put(wall & (YY + 0.5 < top + 1.0), 'nm_adobe', 7.2)
    for x0, x1, z, ramp, step in M['stalls']:
        h, hem, foot = cam.row(M['roof'], z), cam.row(M['roof'] - M['valance'], z), cam.row(0.0, z)
        rise = M['peak'] * cam.f / z
        mid, half = (x0 + x1 + 1) / 2, (x1 - x0 + 1) / 2
        cols = (XX >= x0) & (XX <= x1)
        crest = h - rise * np.clip(1 - np.abs(XX + 0.5 - mid) / half, 0, 1)
        roof = cols & (YY + 0.5 >= crest) & (YY + 0.5 < hem + 0.5)
        T.put(roof, ramp, step)
        T.put(roof & (YY + 0.5 >= hem - 0.5), ramp, step - 1.6)
        front = cols & (YY + 0.5 >= hem + 0.5) & (YY + 0.5 < foot + 0.5)
        T.put(front, 'nm_fabric_teal', whole(2.0 + 0.4 * (vn(XX / 3.0, YY / 2.0, 1.0, seed + int(z)) - 0.5), 2))
        counter = cam.row(M['counter'], z)
        T.put(front & (YY + 0.5 >= counter) & (YY + 0.5 < counter + 1.0), 'nm_fabric_teal', 3.0)


def canopy(T, cam, C):
    """The stall's canopy overhead, seen from under it: the front valance across the top of the picture in the sun, its hem scalloped; the fabric's underside in its own warm shade running back
    to the far edge, two roof struts converging toward it; the back valance hanging from that edge, seen from inside; and the soft shade it casts on the floor. Returns the shade's mask."""
    zf, zb, e, val = C['front'], C['back'], C['eave'], C['valance']
    top_f, hem_f = cam.row(e, zf), cam.row(e - val, zf)
    edge_b, hem_b = cam.row(e, zb), cam.row(e - val, zb)
    bump = np.sin(np.pi * (((XX + C['scallop_phase']) % C['scallop']) + 0.5) / C['scallop'])
    # the floor in its shade, softening over two rows at the canopy's back edge
    fb = cam.row(0.0, zb) + C['reach']
    soft = np.clip((YY + 0.5 - fb) / 2.0 + 0.5, 0, 1)
    floor = (T.name == T.index('nm_tan')) & (soft > 0)
    T.step = np.where(floor, np.clip(T.step - 2.0 * soft, 0, 10), T.step)
    # the back valance, its inside in shade, scalloped
    T.put((YY + 0.5 >= edge_b) & (YY + 0.5 < hem_b + 1.2 * bump), 'nm_roast_canopy', 2.6)
    # the underside, a little lighter toward the back where the sun comes through it
    under = (YY + 0.5 >= hem_f - 1.0) & (YY + 0.5 < edge_b + 0.5)
    u = np.clip((YY + 0.5 - hem_f) / max(1.0, edge_b - hem_f), 0, 1)
    T.put(under, 'nm_roast_canopy', whole(2.2 + 1.6 * u + 0.3 * (vn(XX / 4.0, YY / 2.0, 1.0, 43) - 0.5), 2))
    T.put(under & (YY + 0.5 >= edge_b - 0.5), 'nm_roast_canopy', 1.8)
    for X in C['struts']:
        for y in range(max(0, int(np.floor(hem_f))), int(np.floor(edge_b))):
            T.dot(cam.col(X, cam.f * (e - cam.eye) / (cam.h - (y + 0.5))) - 0.5, y, 'nm_roast_canopy', 1.8)
    # the front valance in the sun, its seam darker at the top and its hem a little shaded
    front = (YY + 0.5 >= top_f) & (YY + 0.5 < hem_f + 1.8 * bump - 0.4)
    T.put(front, 'nm_roast_canopy', whole(6.4 + 0.4 * (vn(XX / 3.0, 0 * XX, 1.0, 44) - 0.5), 2))
    T.put(front & (YY + 0.5 < top_f + 1.0), 'nm_roast_canopy', 5.0)
    T.put(front & (YY + 0.5 >= hem_f - 0.5), 'nm_roast_canopy', 5.4)
    return YY + 0.5 >= fb


def ground(T, cam, seed=61):
    """The dirt lot in the sun from the far wall to the stall, in perspective: tan, a little paler far off, with soft gravel mottling in ground coordinates."""
    gx, gz = cam.ground()
    on = np.isfinite(gz)
    zz = np.where(on, gz, 1e3)
    grit = vn(gx * 3.0, zz * 3.0, 1.0, seed)
    T.put(on, 'nm_tan', whole(5.0 + 0.6 * np.clip((zz - 6.0) / 3.0, -1, 1) + 0.7 * (grit - 0.5), 2))
    return on


def shadows(T, on, spots, flame, pool):
    """Short shadows thrown down to the right on the sunlit dirt (`on`): soft ellipses (x, row, half width, half height, depth in steps); and the flame's warm pool on the dirt under the
    drum, lifting the tan along its own ramp with the burner's strength."""
    drop = np.zeros((N, N))
    for x, y, rx, ry, d in spots:
        e = ((XX + 0.5 - x) / rx) ** 2 + ((YY + 0.5 - y) / ry) ** 2
        drop = np.maximum(drop, d * np.clip(1.6 - e, 0, 1) ** 0.5)
    px, py, rx, ry = pool
    lift = 1.6 * flame * np.exp(-((XX + 0.5 - px) / rx) ** 2 - ((YY + 0.5 - py) / ry) ** 2)
    T.step = np.where(on & (T.step >= 0), np.clip(T.step - whole(drop, 2) + whole(lift, 2), 0, 10), T.step)


# ---- the roaster drum

class Drum:
    """The roaster's drum, a steel-mesh cylinder lying on its side and turned a little so that its near (right) end faces us: that end an ellipse, a steel plate with a lit rim and a hub where
    the crank's axle enters. The far end is smaller and a touch higher, as perspective draws it, so the top and bottom edges run gently together toward it and round off into its half ellipse.
    Each pixel on the curved front knows its height round the axle (v, -1 at the top to 1 at the bottom) and its arc s, so the wires are sparse slanted lines all one way, (x + s) on a period,
    bending where the surface turns away at the top and bottom; the far side's wires are never drawn, so nothing crosses. The surface is shaded round: a pale band along the upper third, mid
    tones, the underside dark and lit orange by the flame. Inside, between the wires, the chiles as distinct pods heaped in the lower half, a few tumbling over the top as it turns. It stands on
    an A of two legs at each end holding the axle, the burner pipe between them."""

    def __init__(self, D, cam):
        self.cam, self.D = cam, D
        z = D['z']
        self.per = cam.f / z
        self.k = D['far']
        self.cy = cam.row(D['axle'], z)
        self.R = D['radius'] * self.per
        self.hw = D['end'] * self.per
        self.xa = D['x0'] + self.k * self.hw
        self.xb = self.xa + D['length'] * self.per
        self.cyf = self.far(self.cy)
        self.x0, self.x1 = int(np.floor(self.xa)), int(np.floor(self.xb))
        self.P = D['period']
        self.foot = cam.row(0.0, z)
        self.rail = cam.row(D['burner'], z)
        self.crank_r = D['crank'] * self.per
        self.tile = pod_tile(self.x1 - self.x0 + 8, 16, D['cell'], D['seed'])

    def far(self, row):
        """A row at the near end carried to the far end: closer to the horizon by the far end's scale."""
        return self.cam.h + (row - self.cam.h) * self.k

    def at(self, xc):
        """The axle's row and the radius at column centre xc, from the far end to the near."""
        t = np.clip((xc - self.xa) / (self.xb - self.xa), 0, 1)
        return self.cyf + (self.cy - self.cyf) * t, self.R * (self.k + (1 - self.k) * t)

    def geometry(self):
        xc = XX + 0.5
        cy, R = self.at(xc)
        v = (YY + 0.5 - cy) / R
        side = (xc >= self.xa) & (xc <= self.xb) & (np.abs(v) < 1)
        capx = (xc - self.xa) / (self.k * self.hw)
        cap = (xc < self.xa) & (capx ** 2 + v ** 2 < 1)
        dx, dy = (xc - self.xb) / self.hw, (YY + 0.5 - self.cy) / self.R
        e = dx * dx + dy * dy
        plate = e <= 1
        return (side | cap) & ~plate, cap, capx, plate, dx, dy, e, v, cy, R

    def paint(self, T, p, flame):
        surf, cap, capx, plate, dx, dy, e, v, cy, R = self.geometry()
        vv = np.clip(v, -0.999, 0.999)
        band = np.exp(-((vv + 0.5) / 0.28) ** 2)
        low = np.clip(vv, 0, 1)
        glow = flame * np.clip((vv - 0.4) / 0.6, 0, 1)
        # inside, above the heap: the far wall in shade, with the pale band of the mesh's sheen across it
        heap_top = cy - self.D['heap'] * R + 0.9 * (vn(XX / 2.5, 0 * XX, 1.0, 71) - 0.5)
        heap = surf & (YY + 0.5 >= heap_top)
        T.put(surf & ~heap, 'nm_steel', whole(2.2 + 1.8 * band, 2))
        # the heap: distinct pods on dark gaps, rising up the wall a row every other pose, darker toward the bottom and warmed by the flame
        kind, tone = self.tile
        th, tw = kind.shape
        ty = (YY.astype(int) - int(round(self.cy - self.R)) + pod_scroll(p)) % th
        tx = (XX.astype(int) - self.x0 + 4) % tw
        k, s = kind[ty, tx], tone[ty, tx]
        T.put(heap & (k == 0), 'nm_green_chile', 1.0)
        T.put(heap & (k == 1), 'nm_green_chile', whole(s - 0.8 * low, 2))
        T.put(heap & (k == 2), 'nm_roast_char', whole(s - 0.4 * low, 2))
        # pods tumbling over the top as it turns, falling back to the heap
        for ax, ph in self.D['air']:
            q = (p + ph) % 8
            if q < 4:
                y = self.cy - 0.8 * self.R + q * (0.8 - self.D['heap']) * self.R / 3.0
                x = self.x0 + ax + (q >= 2)
                for i, st in ((0, 5.6), (1, 4.6), (2, 4.0)):
                    xi, yi = int(x + i), int(round(y + 0.5 * i * (ph % 2 * 2 - 1)))
                    if 0 <= yi < N and 0 <= xi < N and surf[yi, xi] and not heap[yi, xi]:
                        T.dot(xi, yi, 'nm_green_chile', st)
        # the wires: one slant only, sparse, bending where the surface turns away
        s_arc = R * self.D['slant'] * np.arcsin(vv)
        wire = surf & (np.abs(v) < 0.9) & (((XX.astype(int) - self.x0) + np.round(s_arc).astype(int) + mesh_shift(p)) % self.P == 0)
        T.put(wire, 'nm_steel', whole(4.8 + 3.4 * band - 2.4 * low, 2))
        T.put(wire & (glow > 0.3) & (flame > 0.55), 'nm_flame', whole(2.4 + 2.0 * glow, 2))
        # the silhouette: the top edge lit, the bottom edge dark or lit by the roar, the far end's hoop round the cap
        near = np.zeros((N, N), bool)
        near[1:] = (surf | plate)[:-1]
        top = surf & ~near
        near[:] = False
        near[:-1] = (surf | plate)[1:]
        bottom = surf & ~near
        T.put(top, 'nm_steel', 6.0)
        T.put(bottom, 'nm_steel', 1.4)
        T.put(bottom & (flame > 0.55), 'nm_flame', whole(1.4 + 1.8 * flame, 2))
        hoop = cap & (capx ** 2 + v ** 2 > 0.45)
        T.put(hoop & ~top & ~bottom, 'nm_steel', whole(3.0 + 3.6 * np.clip(-v, 0, 1), 2))
        # the near end: a plate lit from the upper left, its rim bright there and dark toward the flame, the hub a dark boss
        T.put(plate, 'nm_steel', whole(3.8 + 0.8 * np.clip(-0.5 * dx - 0.8 * dy, -1, 1), 2))
        rim = plate & (e > 0.5)
        T.put(rim, 'nm_steel', whole(2.2 + 5.4 * np.clip(0.3 - 0.4 * dx - 0.9 * dy, 0, 1), 2))
        T.put(rim & (dy > 0.8) & (flame > 0.55), 'nm_flame', whole(1.4 + 1.8 * flame, 2))
        hub = plate & ((dx * self.hw) ** 2 + (dy * self.R) ** 2 < 1.6)
        T.put(hub, 'nm_steel', 1.2)
        self.on = surf | plate

    def leg(self, T, x0, y0, x1, y1, step):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            q = i / n
            T.dot(x0 + (x1 - x0) * q - 0.5, y0 + (y1 - y0) * q - 0.5, 'nm_steel', step)

    def back(self, T):
        """The far end's A, drawn first so the drum hides its top."""
        a = self.D['spread'] * self.per * self.k
        foot = self.far(self.foot)
        for side in (-1, 1):
            self.leg(T, self.xa, self.cyf, self.xa + side * a, foot, 1.4)

    def front(self, T, flame):
        """The burner pipe from end to end, its flames, and the near end's A: two legs from the hub to the ground, a cross bar at the pipe."""
        r0, r1 = self.far(self.rail), self.rail
        for x in range(self.x0, self.x1 + 1):
            t = (x + 0.5 - self.xa) / (self.xb - self.xa)
            y = r0 + (r1 - r0) * t
            T.dot(x, y - 0.5, 'nm_steel', 3.2)
            T.dot(x, y + 0.5, 'nm_steel', 1.4)
        self.flames(T, flame, r0, r1)
        a = self.D['spread'] * self.per
        for side in (-1, 1):
            self.leg(T, self.xb, self.cy + 1.2, self.xb + side * a, self.foot, 1.8)
            T.dot(self.xb + side * a - 0.5 + side, self.foot - 0.5, 'nm_steel', 1.4)
        f = (r1 - self.cy) / (self.foot - self.cy)
        for x in range(int(np.floor(self.xb - a * f)) + 1, int(np.floor(self.xb + a * f))):
            T.dot(x, r1 - 0.5, 'nm_steel', 2.4)

    def flames(self, T, flame, r0, r1):
        """The gas flames along the pipe as one ragged sheet: a blue base, orange above it, a softer tip; tongues of unlike height travel slowly along it, all rising and falling with the
        burner's strength, licking the drum's belly only when it roars."""
        t = self.t
        for x in range(self.x0 + 1, self.x1):
            q = (x + 0.5 - self.xa) / (self.xb - self.xa)
            rail = int(round(r0 + (r1 - r0) * q - 0.5))
            cy, R = self.at(x + 0.5)
            gap = rail - 1 - (cy + R - 0.5)
            u = x - self.x0
            tongue = 0.5 + 0.3 * np.sin(2 * np.pi * (u / 4.6 - t / 11.0)) + 0.2 * np.sin(2 * np.pi * (u / 2.9 + t / 16.0) + 1.3)
            h = 0.9 + (gap + 0.6) * flame * (0.35 + 0.65 * tongue)
            n = int(np.floor(h))
            frac = h - n
            for i in range(n + 1):
                y = rail - 1 - i
                if i == 0:
                    T.dot(x, y, 'nm_roast_gas', 4.4 + 1.2 * flame)
                elif i < n:
                    T.dot(x, y, 'nm_flame', whole(6.6 - 1.0 * i / max(1, n) + 0.6 * flame, 2))
                elif frac > 0.45:
                    T.dot(x, y, 'nm_flame', whole(4.2 + 1.2 * frac, 2))


POD_SHAPES = (['.LLL', 'SSS.'], ['LLL.', '.SSS'], ['..L', '.LS', 'LS.'], ['L..', 'SL.', '.SL'], ['LLLL', '.SS.'])


def pod_tile(w, h, cell, seed):
    """A heap of distinct chile pods, w x h and wrapping both ways: (kind, tone) per pixel, kind 0 the dark gap between pods, 1 green skin (lit along its top, shaded below), 2 a blistered
    patch. One pod to a cell of a staggered grid, its shape one of a few lengths and slants, so the pods never merge into a field."""
    rng = np.random.default_rng(seed)
    kind = np.zeros((h, w), int)
    tone = np.zeros((h, w))
    cw, ch = cell
    for j in range(h // ch):
        for i in range(-(-w // cw)):
            shape = POD_SHAPES[int(rng.integers(len(POD_SHAPES)))]
            ox, oy = i * cw + (j % 2) * (cw // 2) + int(rng.integers(0, 2)), j * ch + int(rng.integers(0, 2))
            lit = float(rng.uniform(5.8, 6.8))
            blister = rng.random() < 0.4
            cells = [(a, b, c) for b, row in enumerate(shape) for a, c in enumerate(row) if c != '.']
            spots = {int(rng.integers(len(cells)))} if blister else set()
            if blister and rng.random() < 0.5:
                spots.add(int(rng.integers(len(cells))))
            for n, (a, b, c) in enumerate(cells):
                x, y = (ox + a) % w, (oy + b) % h
                if n in spots:
                    kind[y, x], tone[y, x] = 2, float(rng.uniform(1.6, 2.8))
                else:
                    kind[y, x], tone[y, x] = 1, lit - (1.2 if c == 'S' else 0.0)
    return kind, tone



# ---- the crank and the roaster

def crank(T, Dm, p):
    """The crank on the drum's right end: the shaft out of the hub, an arm that turns in the plane of the end (seen a little from the side, so its tip goes round a narrow ellipse), and a wooden
    handle pointing out to the roaster. Returns the handle's end."""
    cy = Dm.cy - 0.5
    th = crank_angle(p)
    x = Dm.x1 + 1
    T.dot(x, cy, 'nm_steel', 6.0)
    tx = x + 0.5 + Dm.D['end'] / Dm.D['radius'] * Dm.crank_r * np.sin(th)
    ty = cy - Dm.crank_r * np.cos(th)
    n = int(max(abs(tx - x), abs(ty - cy)) * 2) + 2
    for i in range(n):
        q = i / (n - 1)
        T.dot(x + (tx - x) * q, cy + (ty - cy) * q, 'nm_steel', 0.8)
    hx, hy = int(round(tx)), int(round(ty))
    T.dot(hx, hy, 'nm_steel', 0.8)
    T.dot(hx + 1, hy, 'nm_wicker', 5.6)
    return hx + 2, hy


ROASTER = {
    # facing left, toward the crank; the near arm is drawn apart, to the handle. h hair, H its lit edge, s skin, S lit cheek, y the eye, n nose, e ear, w shirt, W its lit front, v its shade,
    # p jeans, P lit, k boots
    'art': ['.hhh..',
            'sshhH.',
            'nyseh.',
            '.sShH.',
            '..ss..',
            '.WWwwv',
            'WWwwwv',
            'WWwwwv',
            'WWwwwv',
            'WWwwwv',
            'WWwwwv',
            '.Wwwwv',
            '.Wwwwv',
            '.wwwwv',
            '.PPpp.',
            '.Pp.pp',
            '.Pp.pp',
            '.Pp.pp',
            '.Pp.pp',
            '.Pp.pp',
            '.Pp.pp',
            'kkk.kk'],
    'face': ['.hhh.',
             'shhH.',
             'nyeh.',
             '.sSh.',
             '..s..',
             'WWwwv',
             'WWwwv',
             'WWwwv',
             'WWwwv',
             '.Wwwv',
             '.wwwv',
             '.PPp.',
             '.Pppp',
             '.Pp.p',
             '.Pp.p',
             '.Pp.p',
             '.Pp.p',
             'kkk.k'],
}


def roaster(T, R, hand):
    """The roaster beside the drum's right end, turning the crank: the body, then the near arm in two sleeve segments from the shoulder by way of an elbow below it, to a heavy glove on the
    handle."""
    rows = ROASTER[R['kind']]
    foot = int(round(R['foot']))
    x = R['x']
    ink = dict(h=('nm_hair', R['hair']), H=('nm_hair', R['hair'] + 2.0), s=('nm_skin', R['skin']), S=('nm_skin', R['skin'] + 1.0), y=('nm_skin', R['skin'] - 1.5),
               n=('nm_skin', R['skin'] + 0.5), e=('nm_skin', R['skin'] - 0.8), w=(R['shirt'][0], R['shirt'][1]), W=(R['shirt'][0], R['shirt'][1] + 1.5),
               v=(R['shirt'][0], R['shirt'][1] - 1.0), p=('nm_denim', 2.0), P=('nm_denim', 3.2), k=('nm_hair', 1.0))
    T.sprite(rows, x, foot, ink)
    top = foot - len(rows) + 1
    sx, sy = x + 1, top + R['shoulder']
    hx, hy = hand
    ex, ey = (sx + hx) / 2 + 0.6, (sy + hy) / 2 + 1.6
    for (ax, ay), (bx, by) in (((sx, sy), (ex, ey)), ((ex, ey), (hx + 1.5, hy))):
        n = int(max(abs(bx - ax), abs(by - ay)) * 2) + 2
        for i in range(n):
            q = i / (n - 1)
            px, py = ax + (bx - ax) * q, ay + (by - ay) * q
            T.dot(px, py, R['shirt'][0], R['shirt'][1] + 1.6)
            T.dot(px, py + 1, R['shirt'][0], R['shirt'][1] + 0.2)
    # the glove: thick tan leather, two by two, its cuff a step darker
    for gx, gy, st in ((hx, hy, 6.4), (hx + 1, hy, 5.6), (hx, hy + 1, 5.4), (hx + 1, hy + 1, 4.6)):
        T.dot(gx, gy, 'nm_roast_burlap', st)
    T.dot(hx + 2, hy, 'nm_roast_burlap', 4.2)
    T.dot(hx + 2, hy + 1, 'nm_roast_burlap', 3.8)


# ---- the queue

def _lean(rows, shift_rows, by=1):
    """The queue's people, facing right toward the drum, leaning in: the top rows moved `by` columns toward the drum. h hair, H lit hair, s skin, S lit cheek, y eye, n nose, e ear, c coat, C its
    lit back, d its shade, a the sleeve, g hand, p trousers, k shoes; b and B a knit cap."""
    out = []
    for i, r in enumerate(rows):
        if i < shift_rows:
            out.append('.' * by + r[:len(r) - by] if r[-by:] == '.' * by else '.' * by + r)
        else:
            out.append(r)
    w = max(len(r) for r in out)
    return [r.ljust(w, '.') for r in out]


def _chin_up(rows):
    """The head tipped back a little: the nose one row higher."""
    out = list(rows)
    out[1], out[2] = rows[1][:-1] + 'n' if rows[1][-1] == '.' else rows[1], rows[2].replace('n', '.')
    return out


ADULT = ['..hhh.',
         '.HhhS.',
         '.hesyn',
         '.hhSs.',
         '..ss..',
         '.CCcc.',
         'CCcccd',
         'CCcacd',
         'CCcacd',
         'CCcacd',
         'CCcacd',
         '.Ccgcd',
         '.Cccc.',
         '..pp..',
         '..pp..',
         '..pp..',
         '..pp..',
         '..pp..',
         '..kkk.']
LONGHAIR = ['..hhh.',
            '.HhhS.',
            'hhesyn',
            'hhhSs.',
            'hh.s..',
            '.CCcc.',
            'CCcccd',
            'CCcacd',
            'CCcacd',
            'CCcacd',
            '.Ccacd',
            '.Ccgcd',
            '.Cccc.',
            '.Ccccd',
            '..pp..',
            '..pp..',
            '..pp..',
            '..pp..',
            '..kkk.']
SHORT = ['..hhh.',
         '.HhhS.',
         '.hesyn',
         '.hhSs.',
         '..ss..',
         '.CCcc.',
         'CCcccd',
         'CCcacd',
         'CCcacd',
         '.Ccgcd',
         '.Cccc.',
         '..pp..',
         '..pp..',
         '..pp..',
         '..pp..',
         '..kkk.']


def _face(rows, drop):
    return [r for i, r in enumerate(rows) if i not in drop]


QUEUE = {}
for _name, _rows, _drop in (('adult', ADULT, (7, 15, 17)), ('longhair', LONGHAIR, (7, 15, 16)), ('short', SHORT, (7, 13))):
    for _ver, _r in (('art', _rows), ('face', _face(_rows, _drop))):
        QUEUE[_name + '-' + _ver] = [_r, _lean(_r, 5), _chin_up(_lean(_r, 7))]


def queue(T, Q, lean):
    """The queue, nearest the drum last: each a sprite on its own foot row, its own skin, hair and coat."""
    for kind, x, foot, skin, hair, coat, trousers, *cap in Q['people']:
        rows = QUEUE[kind + '-' + Q['ver']][lean]
        if cap:
            rows = [r.replace('h', 'b').replace('H', 'B') if i < 2 else r for i, r in enumerate(rows)]
        ink = dict(h=('nm_hair', hair), H=('nm_hair', hair + 2.2), s=('nm_skin', skin), S=('nm_skin', skin + 1.0), y=('nm_skin', skin - 1.6), n=('nm_skin', skin + 0.4),
                   e=('nm_skin', skin - 0.9), g=('nm_skin', skin), c=(coat[0], coat[1]), C=(coat[0], coat[1] + 1.4), d=(coat[0], coat[1] - 1.0), a=(coat[0], coat[1] - 0.6),
                   p=(trousers[0], trousers[1]), k=('nm_hair', 0.8))
        if cap:
            ink.update(b=(cap[0][0], cap[0][1]), B=(cap[0][0], cap[0][1] + 1.2))
        T.sprite(rows, x, int(round(foot)), ink)


# ---- the sacks

SACK_LYING = ['.TTTTTTTT...',
              'TTTtTTTTTk..',
              'tttTttttTkKf',
              'tuuuuuuuuk..',
              '.vvvvvvvv...']
SACK_TIED = ['..kf..',
             '..KK..',
             '.tTTt.',
             'tTTTTu',
             'tTTTtu',
             'tTtTTu',
             'tTTTTu',
             'tTTtTu',
             '.vvvv.']
SACK_UP = ['.gGgGg.',
           'rgGggGr',
           'rRRRRRr',
           'tTTTTtu',
           'tTTTtTu',
           'tTtTTTu',
           'tTTTTtu',
           '.vvvvv.']


def sacks(T, S):
    """Burlap sacks of green chiles waiting beside the roaster: lying ones stacked, each tied at its far end, and one standing open with chiles at its rolled mouth. No mark or letter on any."""
    for kind, x, foot, lit in S:
        rows = {'lying': SACK_LYING, 'tied': SACK_TIED, 'up': SACK_UP}[kind]
        ink = dict(t=('nm_roast_burlap', lit - 1.0), T=('nm_roast_burlap', lit), u=('nm_roast_burlap', lit - 2.0), v=('nm_roast_burlap', lit - 3.6), k=('nm_roast_burlap', lit - 2.4),
                   K=('nm_hair', 2.4), f=('nm_roast_burlap', lit - 0.6), r=('nm_roast_burlap', lit + 0.6), R=('nm_roast_burlap', lit - 0.4), g=('nm_green_chile', 3.4), G=('nm_green_chile', 5.6))
        T.sprite(rows, x, foot, ink)


# ---- sparks and smoke

def sparks(T, S, p):
    """A few slow warm sparks: each rises a row a pose from the flame's edge, drifting a little, cooling over six poses."""
    for start, x, y, drift in S:
        q = (p - start) % BEATS
        if q < 8:
            px, py = x + round(drift * q), y - q
            T.dot(px, py, 'nm_flame', (5.2, 6.6, 7.6, 7.4, 6.8, 6.0, 5.2, 4.4)[q])


def puff_path(P, e, a):
    """Where the smoke emitted at pose e is a poses later: up in a lazy curl, or, for the puffs the roar raised, up and then along to the queue."""
    sx, sy = P['source']
    rise = (sx + 1.6 * np.sin(a * 0.42 + 0.6) - 0.35 * a, sy - P['climb'] * a)
    w = float(np.interp(e, [0, 1, 3, 7, 10, 32], [0.3, 0.6, 1.0, 1.0, 0.0, 0.0]))
    up = P['lift']
    drift = (sx - P['blow'] * max(0.0, a - up) + 0.8 * np.sin(a * 0.5), sy - P['climb'] * min(a, up) + 0.25 * max(0.0, a - up) * P['settle'])
    return rise[0] * (1 - w) + drift[0] * w, rise[1] * (1 - w) + drift[1] * w, w


def smoke(im, P, p, art):
    """The smoke as a veil mixed into the picture in fixed levels: soft round puffs emitted every pose, widening and thinning with age; denser and a little greyer near the drum."""
    S = P['smoke']
    alpha = np.zeros((N, N))
    grey = np.zeros((N, N))
    for e in range(BEATS):
        a = (p - e) % BEATS
        x, y, w = puff_path(S, e, a)
        life = S['life'] * (1 - w) + S['life_blown'] * w
        if a >= life:
            continue
        r = 0.9 + S['grow'] * a
        k = (S['dense'] + 0.25 * w * (flame_at(e) > 0.6)) * (1 - a / life) ** 1.2
        d2 = ((XX + 0.5 - x) ** 2 + ((YY + 0.5 - y) * 1.15) ** 2) / (r * r)
        g = k * np.exp(-d2)
        alpha = 1 - (1 - alpha) * (1 - g)
        grey = np.maximum(grey, g * np.clip(1 - a / 5.0, 0, 1))
    alpha *= 0.8 + 0.4 * vn(XX / 3.0, YY / 2.0, 1.0, 91)
    if not art:
        alpha *= np.clip((YY - S['ceiling']) / 3.0, 0, 1)
    levels = np.array([0.0, 0.1, 0.2, 0.3, 0.42, 0.55])
    q = levels[np.clip(np.searchsorted(levels, alpha * 1.0, side='right') - 1, 0, len(levels) - 1)]
    tint = np.array(rgb('#E4DED4'), float) * (1 - grey[..., None] * 0.5) + np.array(rgb('#9C968E'), float) * grey[..., None] * 0.5
    return im * (1 - q[..., None]) + tint * q[..., None]


# ---- the plan of each version

PLAN = {
    True: dict(
        cam=(56.0, 36),
        sky=[(0, 4.0), (14, 4.8), (26, 5.6), (36, 6.2)],
        canopy=dict(front=2.65, back=4.8, eave=3.4, valance=0.25, scallop=4, scallop_phase=1, struts=(-0.9, 0.9), reach=-4.0, dim=0.3),
        market=dict(wall_z=26.0, wall_h=1.4, roof=2.5, valance=0.25, peak=0.5, counter=0.4,
                    stalls=[(-3, 19, 13.0, 'nm_fabric_blue', 6.0), (21, 33, 15.0, 'nm_fabric_purple', 6.0), (45, 63, 13.0, 'nm_fabric_gold', 6.4)]),
        tree=dict(x=39, y=30, rx=6, ry=4, billows=22, limbs=[(39, 35, 39, 31)]),
        drum=dict(x0=19, z=3.5, length=1.15, radius=0.5, end=0.2, far=0.88, axle=1.1, burner=0.3, crank=0.22, period=4, slant=1.0, heap=0.1, spread=0.3,
                  cell=(4, 3), seed=5, air=[(3, 0), (8, 3), (13, 5), (17, 6)]),
        roaster=dict(kind='art', x=49, z=4.3, skin=4.2, hair=0.6, shirt=('nm_cloth_green', 2.6), shoulder=6, waist=12),
        queue=dict(ver='art', z=5.0, people=[('longhair', 0, 0, 8.2, 4.4, ('nm_cloth_plum', 3.0), ('nm_denim', 1.6)),
                                              ('adult', 6, 0, 3.0, 0.4, ('nm_denim', 2.8), ('nm_steel', 2.0)),
                                              ('short', 12, 0, 6.2, 1.6, ('nm_cloth_red', 2.6), ('nm_hair', 2.0), ('nm_denim', 4.6))]),
        sacks=[('tied', 58, 56, 6.0), ('up', 55, 58, 6.6), ('lying', 53, 63, 6.8)],
        sparks=[(30, 17, 56, -0.25), (2, 16, 55, -0.1), (5, 17, 54, -0.15), (11, 16, 56, -0.2), (20, 17, 55, 0.1)],
        shade=[(4.5, 5.0, 3.5), (10.5, 5.0, 3.5), (16.5, 5.0, 3.2), (56, 4.3, 4.0), (60, 4.6, 3.5)],
        smoke=dict(source=(30.0, 38.0), climb=1.2, lift=6.0, blow=1.6, settle=1.2, life=20, life_blown=22, grow=0.24, dense=0.55, ceiling=0),
    ),
    False: dict(
        cam=(46.0, 44),
        sky=[(0, 4.5), (28, 5.0), (44, 6.0)],
        canopy=dict(front=3.78, back=7.0, eave=3.0, valance=0.25, scallop=4, scallop_phase=3, struts=(-1.0, 1.0), reach=0.0, dim=0.3),
        market=dict(wall_z=26.0, wall_h=1.4, roof=2.5, valance=0.25, peak=0.5, counter=0.4,
                    stalls=[(-3, 18, 13.0, 'nm_fabric_blue', 6.0), (20, 32, 15.0, 'nm_fabric_purple', 6.0), (34, 52, 13.0, 'nm_fabric_gold', 6.4), (54, 68, 14.0, 'nm_fabric_red', 5.8)]),
        tree=None,
        drum=dict(x0=19, z=4.0, length=1.3, radius=0.5, end=0.2, far=0.88, axle=1.1, burner=0.3, crank=0.22, period=4, slant=1.0, heap=0.1, spread=0.3,
                  cell=(4, 3), seed=9, air=[(3, 0), (8, 3), (12, 6)]),
        roaster=dict(kind='face', x=42, z=4.3, skin=4.2, hair=0.6, shirt=('nm_cloth_green', 2.6), shoulder=6, waist=10),
        queue=dict(ver='face', z=5.0, people=[('longhair', 0, 0, 8.2, 4.4, ('nm_cloth_plum', 3.0), ('nm_denim', 1.6)),
                                               ('adult', 6, 0, 3.0, 0.4, ('nm_denim', 2.8), ('nm_steel', 2.0)),
                                               ('short', 12, 0, 6.2, 1.6, ('nm_cloth_red', 2.6), ('nm_hair', 2.0), ('nm_denim', 4.6))]),
        sacks=[('tied', 52, 58, 6.0), ('up', 48, 60, 6.6), ('tied', 57, 59, 6.4), ('lying', 50, 63, 6.8)],
        sparks=[(30, 17, 58, -0.25), (2, 16, 57, -0.1), (5, 17, 56, -0.15), (11, 16, 58, -0.2), (20, 17, 57, 0.1)],
        shade=[(4.5, 5.0, 3.0), (10.5, 5.0, 3.0), (16.0, 5.0, 2.4), (48, 4.3, 3.5), (55, 4.6, 4.0)],
        smoke=dict(source=(28.5, 45.5), climb=1.0, lift=6.0, blow=1.4, settle=0.6, life=14, life_blown=21, grow=0.22, dense=0.55, ceiling=30),
    ),
}


def dim(T, before, by):
    """The canopy's soft shade on whatever was painted since `before`."""
    on = (T.step != before.step) | (T.name != before.name)
    T.step = np.where(on & (T.step >= 0), np.clip(T.step - by, 0, 10), T.step)


def scene(art, p=0):
    P = PLAN[art]
    cam = Camera(*P['cam'])
    T = Tones()
    sky(T, P['sky'], ramp='nm_day')
    if P['tree']:
        cottonwood(T, P['tree'])
    lot = ground(T, cam)
    market(T, cam, P['market'])
    canopy(T, cam, P['canopy'])
    flame = flame_at(p)
    Dm = Drum(P['drum'], cam)
    Dm.t = p
    foot = Dm.foot
    spots = [((Dm.x0 + Dm.x1) / 2 + 3, foot - 0.6, (Dm.x1 - Dm.x0) / 2 + 2, 1.6, 1.6)]
    for sx, sz, w in P['shade']:
        spots.append((sx, cam.row(0.0, sz) - 0.3, w, 1.0, 1.4))
    shadows(T, lot, spots, flame, ((Dm.x0 + Dm.x1) / 2, Dm.rail + 2.5, (Dm.x1 - Dm.x0) / 2 + 1, 2.6))
    before = T.copy()
    sacks(T, P['sacks'])
    Q = P['queue']
    Q = dict(Q, people=[(k, x, cam.row(0.0, Q['z']) - 0.5, *rest) for k, x, _, *rest in Q['people']])
    queue(T, Q, lean_at(p))
    dim(T, before, P['canopy']['dim'])
    Dm.back(T)
    Dm.paint(T, p, flame)
    Dm.front(T, flame)
    hand = crank(T, Dm, p)
    before = T.copy()
    R = dict(P['roaster'], foot=cam.row(0.0, P['roaster']['z']) - 0.5)
    roaster(T, R, hand)
    dim(T, before, P['canopy']['dim'])
    sparks(T, P['sparks'], p)
    uncross(T)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return smoke(im, PLAN[art], p, art)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'roaster')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    skies = {'october morning': [(y, pk.shade('nm_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
