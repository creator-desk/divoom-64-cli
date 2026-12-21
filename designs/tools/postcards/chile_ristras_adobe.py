"""chile-ristras-adobe: strings of red chile hang along an adobe wall with a turquoise door, a ladder, a sleeping dog and gold cottonwood leaves blowing past; New Mexico, on a 64x64 LED panel.

The picture. A clear October afternoon in New Mexico. A warm pink-tan adobe wall stands under a turquoise sky, its parapet's top soft and rounded, a row of vigas (the round ends of the roof beams)
evenly spaced along it just under the parapet, each casting a short shadow down and to the right. Three red chile ristras hang from the vigas at unlike lengths: tight clusters of glossy red pods
tied in bunches on a pale string, tapering to a point, each with its shadow on the wall beside it. To the right the wall steps back into a shaded entry; there a plain board door in turquoise paint,
with an iron latch and a wooden lintel, stands mostly in the shade the nearer wall casts, and a wooden ladder leans on the recessed wall up to its roof between two vigas, its two rails on the ground
and at the parapet's edge, its rungs ending at the rails. A tan-brown dog with a pale muzzle and paws sleeps curled on its side in the shade at the door's foot, its head on its front paws, an ear
flopped over, its tail curled round toward its nose. A cottonwood branch of gold leaves reaches in at the top right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A few gold leaves come off the cottonwood one after another and blow slowly down and to the left across the wall, never
in a grid. The dog breathes slowly, its back rising and falling four times a loop; when a leaf blows past its head its ear flicks once, then it sleeps on. Frame 0: the leaves spread out, the dog asleep.

The face. The sky holds the clock; the wall's parapet lies on row 30, the cottonwood branch keeps to the right-hand column, and the leaves come down that column before they cross the wall, so nothing
beside the clock changes.

Light. The sun stands up and to the left, 35 degrees high and 45 degrees round from straight ahead, so everything that stands out from the wall throws its shadow down and to the right by about
as much as it stands out: a viga's end (0.25 m) 3 px both ways in the art, a ristra hung at its tip the same, the ladder's rails from nothing at the parapet to 3 px at the foot (0.3 m out), the nearer
wall's corner a band 1.0 m wide over the recessed wall, its top edge falling a row a column. The cottonwood stands near us, off the panel at the right; its crown's shadow lies in lobes over the near
ground at the lower right, with flecks of sun.

Scale (a person is 1.7 m; a dog 0.5 m at the shoulder). Art: the nearer wall 11 px a metre, 3.3 m from the ground to the parapet's top (rows 15-50); the recessed wall 1.0 m behind it at 9.6 px a
metre (rows 18-47); vigas 0.25 m (3 px) every 0.9 m (10 px); ristras 1.45-1.7 m long (16-19 rows) and 0.6 m across with their pods (7 px); the door 0.95 m by 2.1 m (9 x 20 px); the ladder 0.4 m
between its rails (5 px), a rung every 0.4 m; the dog drawn larger than life so that it reads: 1.5 m from tail to nose and 0.65 m high (16 x 7 px at 10.4 px a metre, on the earth at the entry's
foot). Face: the nearer wall 8.5 px a metre (rows 30-58), vigas 2 px every 8, ristras 11-13 rows, the door 7 x 15 px, the ladder 4 px wide, the dog 14 x 5 px.

Ramps (nm_*) and the helpers Tones, poly, uncross, inks, vn, ease, whole, colours, beat, curve, sky and adobe_wall come from the series' opener, balloon_glow.py; nm_ristra_wood (vigas, lintel,
ladder and cottonwood twigs, weathered wood) is new here. adobe_wall is used here in a moving design for the first time, with two new arguments, `mottle` and `grain`: the opener's fine half-step
mottling made pale blocks on a large wall that read as masonry. The door is drawn by `door` (lintel, lit reveal, a two-pixel latch between seams, the corner's shade), not by adobe_wall's own."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chile-ristras-adobe'
FRAMES, SPEED = 48, 200
META = {"title": "Ristras", "category": "creative",
        "description": "Strings of red chile hang from the vigas of a pink adobe wall in New Mexico beside a turquoise door and a wooden ladder, a dog asleep in the shade and gold cottonwood "
                       "leaves blowing past. #newmexico #chile #pixelart"}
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






def adobe_wall(T, x0, x1, top, foot, ramp='nm_adobe', lit=6.4, door=None, seed=7, mottle=0.6, grain=2.0):
    """An adobe wall from column x0 to x1, its parapet's top on row `top` with soft rounded corners and a slightly wavering line, plastered in faint mottling; its shadow band under the parapet.
    door: (x, width, height) a plain board door in turquoise paint, its boards upright, an iron latch, no cross panel. mottle: how far the plaster's patches stray in steps, grain their size
    in pixels (a small grain at half steps makes pale blocks that read as masonry: keep mottle 0.35 or less there)."""
    wav = 0.5 * (vn(XX / 3.0, 0 * XX, 1.0, seed) - 0.5)
    on = (XX >= x0) & (XX <= x1) & (YY >= np.round(top + wav + (np.minimum(XX - x0, x1 - XX) < 1.5))) & (YY <= foot)
    T.put(on, ramp, whole(lit + mottle * (vn(XX / grain, YY / grain, 1.0, seed + 1) - 0.5) - 1.6 * (YY < top + 2.5) * (YY > top + 1.2), 2))
    if door:
        dx, w, h = door
        d = (XX >= dx) & (XX < dx + w) & (YY > foot - h) & (YY <= foot)
        T.put(d, 'nm_turquoise', whole(5.0 - 1.2 * ((XX - dx) % 3 == 2), 2))
        T.dot(dx + w - 2, foot - h // 2, 'nm_steel', 1.0)
    return on



# ---- this design's own ramp
pk.register_ramps({
    # weathered wood of vigas, lintels, ladders and cottonwood twigs: violet brown shade (0-2), grey brown (3-5), silver tan in sun (6-8), pale (9-10)
    'nm_ristra_wood': pk.make_ramp(['#1E1622', '#3E2E30', '#6A5244', '#98785C', '#C4A684', '#ECDCC0']),
})

# the sun's shadow: down and to the right by as many pixels as a thing stands out from the wall (45 degrees round, 35 high)


def paint_shadow(T, mask, on, step):
    """Lay a cast shadow `mask` over the parts of a wall `on`, at the wall's own ramp step `step`."""
    m = mask & on
    T.put(m, 'nm_adobe', np.broadcast_to(step, (N, N)))


def shift(mask, dx, dy):
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = np.nonzero(mask)
    xs, ys = xs + dx, ys + dy
    k = (xs >= 0) & (xs < w) & (ys >= 0) & (ys < h)
    out[ys[k], xs[k]] = True
    return out


def sprite_mask(rows, x0, top):
    m = np.zeros((N, N), bool)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch not in '. ' and 0 <= x0 + i < N and 0 <= top + j < N:
                m[top + j, x0 + i] = True
    return m


# ---- the cottonwood branch at the top right: a twig of weathered wood and ragged clumps of gold leaves with sky between, lit on their upper left

def branch(T, twigs, clumps, seed=31):
    for pts in twigs:
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            n = int(max(abs(xb - xa), abs(yb - ya)) * 2) + 1
            for i in range(n + 1):
                q = i / n
                T.dot(xa + (xb - xa) * q - 0.5, ya + (yb - ya) * q - 0.5, 'nm_ristra_wood', 2.0)
    for cx, cy, r in clumps:
        dx, dy = XX + 0.5 - cx, YY + 0.5 - cy
        d = np.hypot(dx, dy * 1.15) / r + 0.55 * (vn(XX, YY, 1.6, seed + int(cx)) - 0.5)
        on = d < 1.0
        lit = -(dx + dy) / (1.4 * r)
        T.put(on, 'nm_cottonwood', whole(5.4 + 1.6 * np.clip(lit, -1, 1) + 0.6 * (vn(XX, YY, 1.3, seed + 7) - 0.5), 2))


# ---- the walls, the vigas, the door and the ground

def walls(T, P):
    """The recessed wall, then the nearer one over it; the band of shade the nearer wall's corner throws on the recessed one. Returns (near, back, band) masks."""
    c = P['corner']
    back = adobe_wall(T, c - 6, N + 4, P['top2'], P['base2'], lit=P['lit'] - 0.2, seed=11, mottle=0.5, grain=5.0)
    near = adobe_wall(T, -6, c, P['top'], P['base'], lit=P['lit'], seed=7, mottle=0.5, grain=5.0)
    back = back & ~near
    # the corner's shadow: a band P['band'] px wide, its top falling a row a column from the nearer parapet's height
    u = XX - c
    band = back & (u >= 1) & (u <= P['band']) & (YY >= P['top'] + 1 + u * 1.0)
    T.put(band, 'nm_adobe', whole(P['shade'] + 0.4 * (vn(XX / 2, YY / 2, 1.0, 12) - 0.5) - 0.6 * (u <= 1), 2))
    return near, back, band


def viga_rows(size):
    # a round beam end: lit on its upper left, its lower right in its own shade
    return {3: ['.ab', 'abc', 'bcc'], 2: ['ab', 'bc']}[size]


def vigas(T, xs, row, size, on, band, off, P):
    """Lay the vigas' shadows on the wall (down and right, smeared from the beam's end back to the wall), then the beam ends."""
    rows = viga_rows(size)
    sh = np.zeros((N, N), bool)
    for x in xs:
        m = sprite_mask(rows, x, row)
        for k in range(1, off + 1):
            sh |= shift(m, k, k)
    paint_shadow(T, sh & ~band, on, P['cast'])
    for x in xs:
        inb = band[min(N - 1, row + 1), min(N - 1, x + 1)]
        lift = -2.2 if inb else 0.0
        T.sprite(rows, x, row + len(rows) - 1, {'a': ('nm_ristra_wood', 7.0 + lift), 'b': ('nm_ristra_wood', 5.5 + lift), 'c': ('nm_ristra_wood', 3.5 + lift)})


def door(T, x, w, top, base, band, lit=5.0, reveal=6.4):
    """A plain board door in turquoise paint: upright boards 3 px wide with a darker seam, its top row in the reveal's shade, a wooden lintel over it, the lit reveal on its right, an iron latch
    between two seams; where the corner's band of shade falls, all of it a few steps darker."""
    d = (XX >= x) & (XX < x + w) & (YY >= top) & (YY <= base)
    sh = np.broadcast_to(band[top + 2][None, :], (N, N))
    seam = ((XX - x) % 3 == 2) & (XX < x + w - 1)
    step = lit - 1.2 * seam - 1.0 * (YY < top + 1.5) + 0.3 * (vn(XX, YY / 4, 1.0, 5) - 0.5)
    step = np.where(sh, step - 2.4, step)
    T.put(d, 'nm_turquoise', whole(step, 2))
    rev = (XX == x + w) & (YY >= top) & (YY <= base) & ~sh
    T.put(rev, 'nm_adobe', reveal)
    lin = (XX >= x - 1) & (XX <= x + w) & (YY >= top - 2) & (YY <= top - 1)
    T.put(lin, 'nm_ristra_wood', np.where(sh, 2.5, np.where(YY == top - 2, 6.0, 4.5)))
    # the latch: a short iron bar on the lit board second from the right, and its catch on the frame
    my = (top + base) // 2
    lx = x + w - 3
    T.dot(lx, my, 'nm_steel', 0.8)
    T.dot(lx + 1, my, 'nm_steel', 1.6)
    return d



def ground(T, P, near, back):
    """Tan earth in the sun from the walls' foot to the panel's foot, a little darker along the walls' foot, softly mottled in perspective; the floor of the entry between the two walls, with the
    triangle of shade the corner throws on it and the shade at the door's foot. Returns the earth's mask and its shade's."""
    c, b1, b2 = P['corner'], P['base'], P['base2']
    depth = np.maximum(YY - b1, 1.0)
    mott = vn(XX / (2.0 + 0.3 * depth), np.log(depth) * 7, 1.0, 41)
    g = (YY > b1) | ((XX > c) & (YY > b2))
    step = 4.4 + 0.5 * np.clip((YY - b1) / 12.0, 0, 1) + 0.5 * (mott - 0.5)
    step = step - 1.0 * ((YY == b1 + 1) & (XX <= c)) - 1.0 * ((YY == b2 + 1) & (XX > c))
    T.put(g, 'nm_tan', whole(step, 2))
    # the entry's floor shade: a little wider than the band at the recessed wall's foot, narrowing by two columns a row toward the nearer wall's line
    u = XX - c
    f = (XX > c) & (YY > b2) & (YY <= b1) & (u <= P['floor_reach'] - 2 * (YY - b2 - 1))
    # and the shade at the door's foot, where the dog sleeps: out from the entry onto the earth in front, its edges leaning down and right with the sun
    e = poly(P['door_shade'])
    f = (f | e) & g
    T.put(f, 'nm_tan', whole(2.4 + 0.3 * (mott - 0.5), 2))
    return g, f


def tree_shade(T, g, lobes, seed=51):
    """The cottonwood's shadow (the tree stands near us, off the panel at the right) on the near ground: the crown's shape laid flat, a few overlapping lobes much wider than tall, their
    edges broken a little, with flecks of sun through the leaves. lobes: (x, row, half width, half height). Returns the mask."""
    d = np.full((N, N), 9.0)
    for x, y, rx, ry in lobes:
        d = np.minimum(d, np.hypot((XX + 0.5 - x) / rx, (YY + 0.5 - y) / ry))
    d = d + 0.35 * (vn(XX, YY, 1.8, seed) - 0.5)
    fleck = (vn(XX / 2.6, YY / 1.1, 1.0, seed + 3) > 0.8) & (d < 0.75)
    on = g & (d < 1.0) & ~fleck
    T.put(on, 'nm_tan', whole(2.8 + 0.3 * (vn(XX / 3, YY / 2, 1.0, seed + 5) - 0.5), 2))
    return on


# ---- the ladder: two rails from the ground to the parapet's edge, rungs that end at the rails; its shadow on the wall moves out with the ladder's foot

def ladder(T, P, wall):
    """Two rails from the ground to the parapet's edge, leaning a pixel out at the foot, with rungs that end at the rails; the rails' shadow on the wall moves out with the foot (each part by
    its distance from the wall), never inside the ladder."""
    x0, gap, top, foot, rung, wall_top, base = P['lx'], P['lgap'], P['ltop'], P['lfoot'], P['lrung'], P['ltop_wall'], P['lbase']
    span = foot - top
    rails, rungs = [], []
    for y in range(top, foot + 1):
        lean = int(round((y - top) / span * P['llean']))
        xl, xr = x0 + lean, x0 + gap + lean
        rails += [(xl, y, 6.6), (xr, y, 5.4)]
        if y > wall_top + 1 and (foot - 1 - y) % rung == 0 and y < foot - 1:
            rungs += [(x, y) for x in range(xl + 1, xr)]
    sh = np.zeros((N, N), bool)
    for x, y, _ in rails:
        o = int(round((y - top) / span * P['lshadow']))
        lean = int(round((y - top) / span * P['llean']))
        xs, ys = x + o, y + o
        if o >= 1 and xs > x0 + gap + lean and 0 <= xs < N and ys <= base:
            sh[ys, xs] = True
    paint_shadow(T, sh, wall, P['cast'])
    for x, y, st in rails:
        T.dot(x, y, 'nm_ristra_wood', st if y < foot else 3.0)
    for x, y in rungs:
        T.dot(x, y, 'nm_ristra_wood', 7.0)


# ---- the ristras: hand-drawn, a pale string, bunches of pods tied round it (pale stems where they are tied), lit on the left, tapering to a point

RISTRA_ART = {
    'a': ['...t...',
          '...t...',
          '..sts..',
          '.mRrrm.',
          'rRrmrrd',
          '.rdRrdk',
          'mRrmrrd',
          '.rRsrmk',
          'rRrmRdd',
          '.mrdrd.',
          'rRrmrrk',
          '.rRdrmd',
          '.mrRrdk',
          '..rRmd.',
          '..mrsk.',
          '..rRdk.',
          '..Rrd..',
          '...rk..',
          '...m...'],
    'b': ['..t....',
          '..t....',
          '.sts...',
          '.rRrmk.',
          'rRrmrd.',
          '.mRdrdk',
          'rRrrmd.',
          '.rdsRmk',
          'mRrmrd.',
          '.rRrddk',
          'rRmrrd.',
          '.mRdrmk',
          '.rRrmd.',
          '..rRmk.',
          '..mrsd.',
          '..Rrk..',
          '..rmd..',
          '..rk...',
          '..m....'],
}
RISTRA_FACE = {
    'a': ['..t..',
          '..t..',
          '.sts.',
          'rRrmk',
          '.Rrmd',
          'mRdrk',
          '.rsmd',
          'rRrdk',
          '.mRrk',
          '.rRmd',
          '.Rrk.',
          '..rd.',
          '..m..'],
    'b': ['.t...',
          '.t...',
          'sts..',
          'rRrmk',
          '.Rdrd',
          'rRrmk',
          '.rsRd',
          'mRrdk',
          '.rRmk',
          '.Rrd.',
          '.rk..',
          '.rd..',
          '.m...'],
}
RISTRA_INK = {'t': ('nm_tan', 8.5), 's': ('nm_grass', 7.5), 'R': ('nm_red_chile', 8.0), 'r': ('nm_red_chile', 6.0), 'm': ('nm_red_chile', 4.5),
              'd': ('nm_red_chile', 3.0), 'k': ('nm_red_chile', 1.5)}


def ristra_rows(master, drop):
    """A ristra of its own length: the master with the listed rows left out."""
    return [r for i, r in enumerate(master) if i not in drop]


def ristras(T, P, near, back, band):
    sprites = RISTRA_ART if P['art'] else RISTRA_FACE
    sh = np.zeros((N, N), bool)
    laid = []
    for cx, top, kind, drop, off in P['ristras']:
        rows = ristra_rows(sprites[kind], drop)
        x0 = cx - len(rows[0]) // 2
        m = sprite_mask(rows, x0, top)
        sh |= shift(m, off, off)
        laid.append((rows, x0, top))
    paint_shadow(T, sh & ~band, near | back, P['cast'])
    for rows, x0, top in laid:
        T.sprite(rows, x0, top + len(rows) - 1, RISTRA_INK)


# ---- the dog, asleep: curled on its side facing right, the head resting on its front paws, one ear flopped over, the spine's curve rising to the haunch at the back, the tail curled round
# along its front toward the nose. b coat, B the back's lit top, H the haunch's lit top, d the thigh's edge, h head, e ear, c the closed eye, s pale muzzle, n nose, w pale paws, l the front legs,
# t tail, q its pale tip, u the belly in shadow; the breath lifts the ribs a row, the ear flicks up once

DOG_ART = {
    'in': ['..BB...........',
           '.BHHB......hh..',
           'BHHbdB....hhhhh',
           'bbbbbdbBdehhhhcs',
           'tbbbbdbbdeehhssn',
           'tbbbwwuuuueewsss',
           '.tttttq..lllwww.'],
    'out': ['..BB...........',
            '.BHH.......hh..',
            'BHHbdB....hhhhh',
            'bbbbbdbBdehhhhcs',
            'tbbbbdbbdeehhssn',
            'tbbbwwuuuueewsss',
            '.tttttq..lllwww.'],
}
DOG_FACE = {
    'in': ['..BB.....hh..',
           '.BHHbB..hhhh.',
           'BHHbdbBdehhcs',
           'tbbbwwudeehssn',
           '.tttttq.llwww.'],
    'out': ['..BB.....hh..',
            '.BHHb...hhhh.',
            'BHHbdbBdehhcs',
            'tbbbwwudeehssn',
            '.tttttq.llwww.'],
}
# the ear when it flicks up: (column, row) of the pixels that turn to ear, and those of the hanging ear that turn back to head
EAR_UP = {True: ([(10, 2), (10, 1)], [(10, 5), (11, 5)]), False: ([(8, 1), (8, 0)], [(9, 3)])}
# a tan-brown dog in the door's shade, darker than the sunlit wall and earth and lighter than the shade it lies in, with a pale muzzle and paws and a black nose
DOG_INK = {'b': ('nm_hair', 5.8), 'B': ('nm_hair', 7.0), 'H': ('nm_hair', 7.4), 'd': ('nm_hair', 4.0), 'h': ('nm_hair', 6.6), 'e': ('nm_hair', 3.0),
           'c': ('nm_hair', 1.4), 's': ('nm_fabric_white', 7.6), 'n': ('nm_hair', 0.2), 'w': ('nm_fabric_white', 8.0), 't': ('nm_hair', 5.0),
           'q': ('nm_fabric_white', 7.6), 'u': ('nm_hair', 4.2), 'l': ('nm_hair', 5.4)}


def dog(T, P, p, flick):
    sprites = DOG_ART if P['art'] else DOG_FACE
    rows = [list(r) for r in sprites['in' if (p + P['breath']) % 8 < 4 else 'out']]
    x, foot = P['dog']
    top = foot - len(rows) + 1
    # its shadow on the earth: a dark row under it, running on a little past its nose, away from the sun
    w = max(len(r) for r in rows)
    for i in range(1, w + P['dog_cast']):
        T.dot(x + i, foot + 1, 'nm_tan', 1.4)
    T.sprite([''.join(r) for r in rows], x, foot, DOG_INK)
    if flick:
        up, down = EAR_UP[P['art']]
        for cx, cy in up:
            T.dot(x + cx, top + cy, *DOG_INK['e'])
        for cx, cy in down:
            T.dot(x + cx, top + cy, *DOG_INK['h'])


# ---- the leaves: a few, each three pixels, blown along its own lane once a loop, off the panel at both ends of it

def along(pts, q):
    d = [np.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    s = q * sum(d)
    for (a, b), l in zip(zip(pts, pts[1:]), d):
        if s <= l:
            f = s / l
            return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        s -= l
    return pts[-1]


# a cottonwood leaf, three pixels, lit on its upper left: lying flat, tipped forward, turned on edge
LEAF_POSES = [((0, 0, 7.0), (1, 0, 6.0), (1, 1, 4.0)), ((0, 0, 7.0), (0, 1, 5.5), (1, 1, 4.0)), ((1, 0, 7.0), (0, 1, 6.0), (1, 1, 4.5))]


def leaves(T, P, p, shade):
    """Each leaf three pixels in one of three tilts, turning a tilt a pose; in the shade of the corner it drops three steps."""
    for k, (pts, ph) in enumerate(P['leaves']):
        q = ((p + ph) % BEATS) / BEATS
        x, y = along(pts, q)
        x, y = int(round(x)), int(round(y))
        for dx, dy, st in LEAF_POSES[(p + k) % 3]:
            xx, yy = x + dx, y + dy
            dim = 3.0 if 0 <= xx < N and 0 <= yy < N and shade[yy, xx] else 0.0
            T.dot(xx, yy, 'nm_cottonwood', st - dim)


def leaf_at(P, k, p):
    pts, ph = P['leaves'][k]
    return along(pts, ((p + ph) % BEATS) / BEATS)


# ---- the plan of each version

PLAN = {
    True: dict(
        art=True,
        sky=[(0, 3.4), (8, 4.4), (18, 5.4), (50, 6.2)],
        corner=36, top=15, base=50, top2=18, base2=47, band=10, lit=5.2, shade=2.4, cast=3.4,
        vigas_near=[3, 13, 23, 33], viga_row=20, vigas_back=[42, 52, 62], viga_row2=22, viga_size=3, viga_off=3,
        door=(40, 9, 28, 47),
        lx=56, lgap=4, ltop=16, lfoot=50, lrung=4, llean=1, lshadow=3, ltop_wall=18, lbase=47,
        # (centre column, top row, kind, rows left out, shadow offset)
        ristras=[(4, 23, 'a', (6, 7), 3), (14, 23, 'b', (), 3), (24, 23, 'a', (11, 12, 14), 3)],
        dog=(38, 51), breath=0, dog_cast=3, floor_reach=19,
        door_shade=[(36.5, 50.5), (38.5, 55.5), (53.5, 55.5), (56.5, 52.5), (55.5, 50.5)],
        tree_lobes=[(56, 61, 14, 4.5), (40, 64, 12, 3.6), (66, 55, 9, 3.2), (26, 66, 9, 2.6)],
        twigs=[[(64, 2), (58, 3.5), (53, 5), (48, 8), (45, 10)], [(57, 3.6), (55, 1)], [(52, 5.4), (50, 1.5)]],
        clumps=[(61, 6, 3.2), (55, 2.4, 2.8), (50, 7.2, 2.9), (45.5, 10.5, 2.3), (58.5, 10, 2.4), (52, 0.5, 2.0), (63, 12, 2.0)],
        leaves=[([(51, 7), (36, 11), (20, 14), (4, 19), (-4, 21)], 0),
                ([(66, 33), (54, 40), (47, 44), (40, 47), (32, 53), (27, 66)], 11),
                ([(47, 10), (37, 18), (30, 27), (22, 37), (15, 50), (11, 66)], 22)],
        flick_leaf=1,
    ),
    False: dict(
        art=False,
        sky=[(0, 4.5), (28, 5.2), (60, 6.2)],
        corner=34, top=30, base=58, top2=32, base2=56, band=8, lit=5.2, shade=2.4, cast=3.4,
        vigas_near=[2, 10, 18, 26], viga_row=34, vigas_back=[40, 48, 56], viga_row2=36, viga_size=2, viga_off=2,
        door=(38, 7, 42, 56),
        lx=51, lgap=3, ltop=30, lfoot=59, lrung=3, llean=1, lshadow=2, ltop_wall=32, lbase=56,
        ristras=[(3, 36, 'a', (6,), 2), (11, 36, 'b', (), 2), (19, 36, 'a', (5, 8), 2)],
        dog=(35, 59), breath=0, dog_cast=2, floor_reach=15,
        door_shade=[(34.5, 58.5), (36, 62.5), (48.5, 62.5), (51, 60.5), (50, 58.5)],
        tree_lobes=[(54, 63, 12, 2.6), (64, 61, 8, 1.8), (40, 65, 9, 2.0)],
        twigs=[[(64, 1), (60, 3), (56.5, 6)], [(61, 2.6), (60, 0)]],
        clumps=[(61.5, 4.5, 2.8), (57.5, 7.5, 2.3), (62, 10, 2.1), (58, 1.5, 1.9)],
        leaves=[([(66, 34), (50, 40), (36, 46), (24, 56), (18, 66)], 0),
                ([(66, 44), (52, 49), (40, 53), (34, 57), (30, 66)], 16),
                ([(60, 9), (57, 20), (60, 30), (56, 42), (59, 54), (56, 66)], 8)],
        flick_leaf=1,
    ),
}


def flick_pose(P):
    """The pose a leaf passes closest over the dog's head, and the ear flicks in the next two."""
    rows = (DOG_ART if P['art'] else DOG_FACE)['in']
    hx, hy = P['dog'][0] + len(rows[0]) - 3, P['dog'][1] - len(rows) + 2
    best = min(range(BEATS), key=lambda p: np.hypot(*(np.array(leaf_at(P, P['flick_leaf'], p)) - (hx, hy))))
    return best


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='nm_day')
    near, back, band = walls(T, P)
    g, floor = ground(T, P, near, back)
    tshade = tree_shade(T, g, P['tree_lobes'])
    door(T, *P['door'], band)
    vigas(T, P['vigas_near'], P['viga_row'], P['viga_size'], near, band, P['viga_off'], P)
    vigas(T, P['vigas_back'], P['viga_row2'], P['viga_size'], back, band, P['viga_off'], P)
    ristras(T, P, near, back, band)
    ladder(T, P, back)
    leaves(T, P, p, band | floor | tshade)
    fp = flick_pose(P)
    dog(T, P, p, flick=(p - fp - 1) % BEATS < 2)
    branch(T, P['twigs'], P['clumps'])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ristras')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    skies = {'october afternoon': [(y, pk.shade('nm_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
