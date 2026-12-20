"""lake-willoughby: two cliffs drop into a long deep lake like a gate, orange forest below them, a lone canoe, a peregrine; Vermont, the held order, on a 64x64 LED panel.

The picture. A clear October afternoon at Lake Willoughby, seen from a height at the lake's north end, looking south down its length. The lake runs away from us, deep blue and narrowing, to Willoughby
Gap, where two mountains face each other across its narrow south end: Mount Pisgah on the left, the taller, its long west-facing cliff of buff and grey granite in full low sun from the right, broken
by long slanting gullies from crest to foot, stepped ledges and dark streaks of weathering, its summit a ragged crest of spruce, growth gathered on the ledges and low in the gullies; and Mount Hor on the right, lower and broader, a shorter band of grey cliff on its east face in cool
shade, forest above and below it. They are unlike each other in height, shape and light. In the gap, far hills lie in haze. Below the cliffs the lower slopes and shores are orange, scarlet and gold
maples with dark spruce among them, and the near treetops of the bluff we stand on frame the bottom corners. The still lake mirrors the cliffs and the forest over most of its width in broad ragged bands, calm far off and broken toward us, the sky's mirror a soft wavering lane between them, a few soft
ripple lines across it.
Out on the water a red canoe with two paddlers in life jackets, a high bow and a short wake; along Pisgah's cliff a peregrine.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). Frame 0: the peregrine glides along the sunlit cliff and the canoe paddles. The falcon half folds its wings
and stoops down the face toward the water, pulls out low over the cliff's foot, the paddlers resting their paddles across the gunwales to watch, and climbs back along the cliff in a long glide to where it began; the paddlers
take up their stroke again. The wake runs back from the stern the whole loop.

The face. The sky holds the clock and date; the two mountains rise only in the side columns (x under 19 and over 43 above row 23), meeting low in the gap at row 32 below the date. On the face the
falcon keeps to the left column above row 28 and to the lower cliff and the water below it, so nothing beside the clock changes.

Scale. One camera per version, the eye about 7 m over the water on the bluff at the north end, a long view (about 300 px a radian in the art): the cliffs are 4 to 5 km away, Pisgah's face about
450 m high and 30 rows. The canoe, 5 m long, is about 95 m out at 3.2 px a metre: 16 px, the paddlers 4 rows over the gunwale (a seated paddler with head about 1.2 m). The peregrine, about 1 m
across the wings, flies some 50 m from us, high over the lake in front of the cliff, 7 px across: at the cliff's own distance a falcon would be far under a pixel. Face: 2.8 px a metre, canoe 14 px.

Ramps: the series' vt_* ramps, copied from the opener (covered_bridge_brook.py on vermont-a), and vt_willoughby_rock, Pisgah's buff granite. Helpers of this design: `woods` (a forested slope of
small crowns lit at their upper right, spruce more toward the top), `spire` (lit on the sun's side), `cliff` (a rock face of buttresses lit on the sun's side, broken blocks, long slanting gullies, streaks of weathering, ledges that
step a row at uneven buttresses, growth on the ledges and in the gullies), `talus`, `mirror` (the still lake's reflection, per column about its own shore, each row slid and softened more toward us,
blued with depth, in broad bands broken more toward us), `soft_ripples`, `stirred` (the wake breaking the mirror behind the canoe),
`canoe` with `PADDLER` sprites and `paddle`, `wake`, and the peregrine's hand-drawn `FALCON` sprites on a hand-laid path of poses (`glide`)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lake-willoughby'
FRAMES, SPEED = 48, 200
META = {"title": "Lake Willoughby", "category": "nature",
        "description": "Mount Pisgah and Mount Hor drop their granite cliffs into the long deep blue of Lake Willoughby in clear October sun, orange forest on the slopes below, "
                       "a red canoe on the water and a peregrine stooping along the cliff. #vermont #autumn #pixelart"}
# the series' text pairs: dark for pale skies, light for dusk, lamplight and night
TEXT = ('#0A1C4A', '#521236')
TEXT_LIGHT = ('#FFF8EA', '#FFD468')

pk.register_ramps({
    # ---- skies
    # clear autumn blue: deep blue (0-2), blue (3-5), pale blue (6-8), warm haze (9-10)
    'vt_day': pk.make_ramp(['#173C94', '#2A5CB8', '#4C88D2', '#8CB8E4', '#CCE0EE', '#F6EEDC']),
    # soft overcast: slate (0-3), grey lilac (4-6), pearl (7-10)
    'vt_overcast': pk.make_ramp(['#2E3450', '#505874', '#7C829C', '#A8ACC0', '#D2D2DC', '#F4F2EE']),
    # sunset and dusk to blue hour: indigo (0-2), violet (3-4), rose (5-6), coral (7-8), gold (9-10)
    'vt_dusk': pk.make_ramp(['#141A4A', '#34306E', '#6A4686', '#C0607C', '#F4986A', '#FFD898']),
    # starry night and blue hour's end: ink (0-2), night blue (3-5), stars (8-10)
    'vt_night': pk.make_ramp(['#05071C', '#0C1438', '#182854', '#32487E', '#7C8EBE', '#EEF0FF']),
    # far hills in haze: blue (0-3), mauve (4-6), pale haze (7-10)
    'vt_haze': pk.make_ramp(['#2C3866', '#4C5886', '#7A789E', '#A898AE', '#CEBEC6', '#F0E4E2']),
    # ---- trees
    # scarlet maple: crimson shade (0-2), red (3-4), scarlet (5-6), vermilion lit (7-8), coral (9-10)
    'vt_scarlet': pk.make_ramp(['#2A0C26', '#62142C', '#A61E2A', '#DE3628', '#FF7448', '#FFCCA8']),
    # orange maple: brown shade (0-2), rust (3-4), orange (5-6), amber lit (7-8), cream (9-10)
    'vt_orange': pk.make_ramp(['#341228', '#7A2C26', '#C4521E', '#F4881C', '#FFBA4C', '#FFE8B0']),
    # butter-yellow maple: olive shade (0-2), ochre (3-4), butter (5-6), lemon lit (7-10)
    'vt_butter': pk.make_ramp(['#3A2C26', '#7C5A22', '#C0921C', '#F0C432', '#FFE27C', '#FFF6D0']),
    # birch gold, greener: olive (0-2), brass (3-5), gold (6-10)
    'vt_birch_gold': pk.make_ramp(['#2E2E22', '#5E5A20', '#9C8E1C', '#D2BE2C', '#F2E27A', '#FCF8D2']),
    # dark spruce: blue black (0-2), dark green (3-5), lit needles (6-8), frost (9-10)
    'vt_spruce': pk.make_ramp(['#08121C', '#0E222E', '#183A3E', '#2A584C', '#56846C', '#A6C6A4']),
    # white pine and cedar, greener
    'vt_pine': pk.make_ramp(['#0E1A16', '#1C3224', '#2E5030', '#4C743A', '#84A458', '#D0E0A0']),
    # green pasture in low sun: blue shade (0-2), green (3-5), sunlit (6-8), pale (9-10)
    'vt_pasture': pk.make_ramp(['#142640', '#1E4446', '#2E6C36', '#5A9A34', '#9CC452', '#E2EEA0']),
    # first snow: blue shade (0-3), lilac white (4-6), sunlit white (7-10)
    'vt_snow': pk.make_ramp(['#3A4478', '#6E7AAE', '#A6B2D6', '#D8E0F0', '#F6F4F2', '#FFFFFF']),
    # bark of maples and birch's dark marks
    'vt_bark': pk.make_ramp(['#18121C', '#342630', '#56403E', '#7E6250', '#AC8C70', '#DCC6A8']),
    # ---- rock and ground
    # grey granite and fieldstone, grey blue in its cracks (1.5-2.5): (0-2) shade, (3-6) grey, (7-10) lit
    'vt_granite': pk.make_ramp(['#1C2032', '#3C4660', '#68728A', '#98A0B0', '#C8CCD2', '#F2F0EC']),
    # slate and dark roofing: ink (0-2), slate (3-6), lit (7-10)
    'vt_slate': pk.make_ramp(['#14141E', '#2A2C3E', '#46485E', '#6C6E84', '#9C9CAE', '#D6D4DC']),
    # dirt road: blue violet shade (0-2), brown (3-5), sunlit tan (6-8), pale dust (9-10)
    'vt_dirt': pk.make_ramp(['#24223E', '#4C3E52', '#7E5E4A', '#A8845E', '#CCAE84', '#F0DEB8']),
    # ---- water
    # brook water: deep tea teal (0-2), teal (3-5), sky in the water (6-8), foam (9-10)
    'vt_brook': pk.make_ramp(['#0A1A26', '#143442', '#1E5664', '#3A8092', '#80B6C8', '#E2F2F4']),
    # lake blue: ink (0-2), deep blue (3-5), blue (6-7), shine (8-10)
    'vt_lake': pk.make_ramp(['#060C26', '#0C1C44', '#183264', '#2C528C', '#6A90C0', '#C8DCF0']),
    # sunset water: indigo (0-2), violet (3-4), rose (5-6), coral (7-8), gold (9-10)
    'vt_sunset_water': pk.make_ramp(['#1A1A44', '#3C3266', '#784A7A', '#C8687A', '#F6A276', '#FFDCA6']),
    # mist, steam, dust in the sun (laid as a veil toward one pale step)
    'vt_mist': pk.make_ramp(['#5A6890', '#8A96B4', '#B6BED2', '#DCE0EA', '#F2F2F4', '#FFFFFF']),
    # ---- paint and wood
    # red barn and bridge paint: wine shade (0-2), barn red (3-5), sunlit red (6-8), rose (9-10)
    'vt_barn_red': pk.make_ramp(['#2A0E26', '#5A1430', '#8C1E30', '#BC3030', '#E0644A', '#F6B498']),
    # white paint, mostly in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'vt_white': pk.make_ramp(['#4A62A8', '#8A9CD0', '#C4CCE4', '#EEE8E0', '#FFF6E6', '#FFFFFA']),
    # weathered wood, grey brown: ink (0-1), dark (2-3), grey brown (4-6), silver (7-10)
    'vt_weathered': pk.make_ramp(['#16121C', '#362C34', '#5C4E50', '#8A786E', '#B8A692', '#E6D8C2']),
    # lamplight, lit windows: dim (0-3), amber (4-6), bright (7-10)
    'vt_lamp': pk.make_ramp(['#3A1E24', '#8A4422', '#D88A2A', '#FFC24E', '#FFE69A', '#FFFCE8']),
    # cellar dark: stone and shelves out of the lamp's reach (0-4), warm where it falls (5-10)
    'vt_cellar': pk.make_ramp(['#0E0C14', '#1E1A24', '#342C32', '#544640', '#80684E', '#B89A70']),
    # ---- animals
    # cow black and white: black (0-1), slate (2-4), grey (5-6), white (7-10)
    'vt_cow': pk.make_ramp(['#0C0C16', '#242430', '#4A4A5A', '#8A8A9A', '#D0D0D8', '#FAFAF4']),
    # fox orange: shade (0-2), rust (3-4), fox (5-6), lit (7-10)
    'vt_fox': pk.make_ramp(['#2A1020', '#6A2618', '#B44A1C', '#E8781E', '#FFB060', '#FFE6C4']),
    # pumpkin orange: shade (0-2), rust (3-4), pumpkin (5-6), lit (7-10)
    'vt_pumpkin': pk.make_ramp(['#3A1422', '#7E3018', '#CC5A12', '#F68A1C', '#FFBC52', '#FFE6A8']),
    # ---- people: skin, hair, cloth, steel
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'vt_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'vt_hair': pk.make_ramp(['#140C16', '#2E1C22', '#583428', '#8A5A38', '#C08E5A', '#EED4A6']),
    'vt_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'vt_cloth_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'vt_cloth_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'vt_cloth_green': pk.make_ramp(['#0E2A30', '#14503E', '#1E7A4A', '#46A85A', '#94D28A', '#E4F6D6']),
    'vt_cloth_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'vt_cloth_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'vt_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
})
FINE = ('vt_day', 'vt_overcast', 'vt_dusk', 'vt_night', 'vt_haze', 'vt_lake', 'vt_brook', 'vt_sunset_water')      # ramps laid in quarter steps; the others in half steps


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


def veil(im, thick, ramp='vt_mist', step=8.0, most=0.85, levels=6):
    """Lay a veil over a coloured picture: each pixel mixed toward one pale step of its ramp by its thickness, in a few fixed levels so nothing shimmers."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]




# ---- this design's own ramp
pk.register_ramps({
    # Pisgah's granite: blue-grey cracks and shade (0-2), grey (3-4), buff grey in the sun (5-7), pale buff on the lit lips (8-10)
    'vt_willoughby_rock': pk.make_ramp(['#1C2034', '#3C4258', '#686A7A', '#9A9286', '#CDBC9E', '#F4E8D0']),
})
ROCK = 'vt_willoughby_rock'


# ---- the light: a clear low October sun in the west-south-west, ahead of us on the right; Pisgah's west face is lit, Hor's east face in shade
SIDE = 1          # crowns and spires are lit on this side (+1: the right)


def sky(T, stops, ramp='vt_day'):
    """The sky from (row, step) stops, in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def far_hills(T, ridges, foot):
    """Far rounded hills in haze in the gap, each a skyline of (x, row) points and a step: the farthest palest, each a little darker toward its foot."""
    for i, (line, step) in enumerate(ridges):
        top = curve(line, XX) + 0.8 * (vn(XX / 2.0, 0 * XX + i, 1.0, 30 + i) - 0.5)
        on = (YY >= np.round(top)) & (YY <= foot)
        T.put(on, 'vt_haze', whole(step - 0.08 * (YY - top), 4))


def below(pts):
    """The pixels on or under a skyline of (x, row) points."""
    return YY >= np.round(curve(pts, XX))


def spire(T, x, foot, tall, inside=None, haze=0.0):
    """A spruce spire: a narrow dark cone `tall` rows high, its foot on row `foot`, one column at the tip widening to three, a lit column on the sun's side, ragged tiers."""
    x = int(round(x))
    top = foot - tall
    for y in range(int(np.ceil(top)), int(foot) + 1):
        k = (y - top) / max(1.0, tall)
        w = 0 if k < 0.3 else 1 if k < 0.8 or (y % 2) else 2
        for dx in range(-w, w + 1):
            if inside is None or (0 <= y < N and 0 <= x + dx < N and inside[y, x + dx]):
                lit = dx * SIDE > 0
                T.dot(x + dx, y, 'vt_spruce', (3.4 if lit else 1.4 if dx else 2.4) + haze)


CROWN_RAMP = ('vt_scarlet', 'vt_orange', 'vt_butter')


def woods(T, on, top, foot, seed=11, cell=(3.4, 2.4), r=(1.2, 0.8), spruce=(0.55, 0.12), mix=(0.30, 0.72), haze=0.0, gap=0.0):
    """A forested slope over the mask `on`, from row `top` (its highest) to `foot`. Under all, a dark ground (spruce green high up, crimson low down); over it small round crowns on a jittered staggered
    grid, laid top down so that nearer (lower) ones overlap, each lit at its upper right toward the sun with a knobbed edge; spruce spires stand among them, many near the top (spruce[0]) and few
    near the foot (spruce[1]). mix: the shares of scarlet and of scarlet plus orange among the maples, the rest butter; butter crowns are laid last and whole and never touch. haze lifts the far
    top toward the sky; gap: a share of the grid left empty, so the ground shows between."""
    k = np.clip((YY - top) / max(1.0, foot - top), 0, 1)
    ground = vn(XX / 2.0, YY / 2.0, 1.0, seed + 9)
    T.put(on & (k < 0.45), 'vt_spruce', whole(1.6 + 0.8 * ground + haze * (1 - k), 2))
    T.put(on & (k >= 0.45), 'vt_scarlet', whole(1.4 + 0.6 * ground + haze * (1 - k), 2))
    cw, ch = cell
    out = []
    y, row = float(top) - 1, 0
    while y < foot + 2:
        x = -2.0 + (row % 2) * cw / 2
        while x < N + 2:
            cx = x + (float(_hash(x, y, seed)) - 0.5) * cw * 0.7
            cy = y + (float(_hash(x, y, seed + 1)) - 0.5) * ch * 0.6
            ix, iy = int(round(cx)), int(round(cy))
            if 0 <= ix < N and 0 <= iy < N and on[iy, ix] and float(_hash(cx, cy, seed + 6)) >= gap:
                kk = float(np.clip((cy - top) / max(1.0, foot - top), 0, 1))
                # spruce and each maple colour lie in drifts, not scattered one by one
                h = 0.6 * float(vn(cx / 5.0, cy / 3.5, 1.0, seed + 2)) + 0.4 * float(_hash(cx, cy, seed + 2))
                ps = spruce[0] + (spruce[1] - spruce[0]) * kk
                g = 0.7 * float(vn(cx / 6.0, cy / 4.0, 1.0, seed + 4)) + 0.3 * float(_hash(cx, cy, seed + 4))
                kind = 3 if h < ps else 0 if g < mix[0] else 1 if g < mix[1] else 2
                out.append((cx, cy, r[0] + r[1] * float(_hash(cx, cy, seed + 3)) + 0.4 * kk, kind, kk))
            x += cw
        y += ch
        row += 1
    for i, (cx, cy, rr, kind, kk) in enumerate(out):
        if kind == 2 and any(kd == 2 and np.hypot(cx - x2, cy - y2) < 1.2 * (rr + r2) for x2, y2, r2, kd, _ in out[:i]):
            out[i] = (cx, cy, rr, 1, kk)
    for cx, cy, rr, kind, kk in [c for c in out if c[3] != 2] + [c for c in out if c[3] == 2]:
        hz = haze * (1 - kk)
        if kind == 3:
            spire(T, cx, cy + rr, 2 * rr + 2.0, on, hz)
            continue
        u, v = (XX - cx) / (rr * 1.15), (YY - cy) / rr
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.10 * np.sin(5 * turn + 2.3 * cx) - 0.06 * np.sin(8 * turn + cy)
        here = (d < 1) & on
        lit = np.hypot(u - 0.45 * SIDE, v + 0.50)
        tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.4], 3.2)
        tone = tone + hz + 0.4 * (float(_hash(cx, cy, seed + 5)) - 0.5)
        T.put(here, CROWN_RAMP[kind], whole(tone - (0.6 if kind == 2 else 0.0), 2))


def cliff(T, on, ribs, ledges, ramp, base, lift, crack, seed=21, tufts=(), cracks=(), cell=(4.6, 5.0), gullies=()):
    """A rock face over the mask `on`. ribs: the broad buttresses of the face, split by upright joints, each joint a line (x at its top row, top row, x at its foot row, foot row); within a
    buttress the tone rises toward its side facing the sun by `lift` steps over its own base (base[i], so no two neighbours match). Over that, broken blocks: cells about `cell` px, taller than wide,
    each a little lighter or darker, some with a lit edge on the sun's side (no dark outlines, which make masonry). cracks: a few long upright lines (x0, row0, x1, row1) at `crack`, broken off where
    noise says. ledges: (x0, row0, x1, row1) lines across part of the face, each stepping a row at uneven buttresses: a lit lip (+1.5), shade under it for two rows. tufts: (x, row, width, kind)
    spruce (3) or maple (0-2) clumps sitting on ledges. gullies: long irregular recesses as (x, row) polylines from crest to foot; streaks of dark weathering run down between them,
    and growth gathers in runs on the ledges and low in the gullies. Returns the mask."""
    xs = np.stack([x0 + (x1 - x0) * np.clip((YY - y0) / max(1.0, y1 - y0), -0.5, 1.5) for x0, y0, x1, y1 in ribs])
    idx = (XX[None] >= xs).sum(0)
    left = np.where(idx > 0, np.take_along_axis(xs, np.clip(idx - 1, 0, len(ribs) - 1)[None], 0)[0], XX - 6)
    right = np.where(idx < len(ribs), np.take_along_axis(xs, np.clip(idx, 0, len(ribs) - 1)[None], 0)[0], XX + 6)
    f = np.clip((XX - left) / np.maximum(1.0, right - left), 0, 1)
    f = f if SIDE > 0 else 1 - f
    tone = np.array(base)[np.clip(idx, 0, len(base) - 1)] - 0.5 * lift + lift * ease(1.3 * f)
    # broken blocks: the nearest of jittered seeds, distances squeezed upright
    cw, ch = cell
    pts = []
    for j in range(int(N / ch) + 2):
        for i in range(int(N / cw) + 2):
            pts.append(((i + 0.8 * (float(_hash(i, j, seed + 11)) - 0.5) + 0.5 * (j % 2)) * cw, (j + 0.8 * (float(_hash(i, j, seed + 12)) - 0.5)) * ch))
    pts = np.array(pts)
    d = ((XX[..., None] - pts[:, 0]) / cw) ** 2 + ((YY[..., None] - pts[:, 1]) / ch) ** 2
    cid = np.argmin(d, -1)
    off = (_hash(cid, 0, seed + 13) - 0.5) * 2.0
    edge = (np.roll(cid, -SIDE, 1) != cid) & (_hash(cid, 1, seed + 14) > 0.55)
    tone = tone + off + 0.9 * edge + 0.4 * (vn(XX / 1.2, YY / 2.0, 1.0, seed) - 0.5)
    for i, (x0, y0, x1, y1) in enumerate(ledges):
        row = y0 + (y1 - y0) * np.clip((XX - x0) / max(1.0, x1 - x0), 0, 1)
        row = np.round(row + np.where(_hash(idx, i, seed + 3) > 0.55, 1, 0))
        span = (XX >= x0) & (XX <= x1)
        tone = np.where(span & (YY == row), tone + 1.5, tone)
        tone = np.where(span & ((YY == row + 1) | (YY == row + 2)), tone - np.where(YY == row + 1, 1.8, 0.9), tone)
    broken = vn(XX / 3.0, YY / 4.0, 1.0, seed + 7) > 0.68
    for x0, y0, x1, y1 in cracks:
        tone = np.where(line_mask(x0, y0, x1, y1) & ~broken, crack, tone)
    # dark streaks of weathering down the face, long and thin, of unlike length
    streak = vn(XX / 0.9, YY / 9.0, 1.0, seed + 20)
    tone = tone - 1.2 * (streak > 0.72) - 0.5 * ((streak > 0.65) & (streak <= 0.72))
    # gullies: long irregular slanting recesses from the crest to the foot, a broad shaded band (its wall turned from the sun) with a darker core, a lit lip on the sun's far side
    for g, pts in enumerate(gullies):
        d = np.full((N, N), 9.0)
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            t = np.clip(((XX - xa) * (xb - xa) + (YY - ya) * (yb - ya)) / max(1e-6, (xb - xa) ** 2 + (yb - ya) ** 2), 0, 1)
            d = np.minimum(d, np.hypot(XX - xa - t * (xb - xa), YY - ya - t * (yb - ya)))
        wide = 1.0 + 0.9 * vn(YY / 3.0, 0 * YY + g, 1.0, seed + 30 + g)
        tone = np.where(on & (d < 0.6), crack + 0.4, np.where(on & (d < wide + 0.6), tone - 2.1, tone))
        lip = on & (d >= wide + 0.6) & (d < wide + 1.6) & (XX * SIDE < np.round(curve(pts, YY)) * SIDE)
        tone = np.where(lip, tone + 0.8, tone)
        T.gully = getattr(T, 'gully', np.zeros((N, N), bool)) | (on & (d < wide + 0.6))
    T.put(on, ramp, whole(np.clip(tone, 0.4, 9.6), 2))
    # growth gathers on the ledges and low in the gullies, in short runs, never alone on bare rock
    for i, (x0, y0, x1, y1) in enumerate(ledges):
        row = np.round(y0 + (y1 - y0) * np.clip((XX - x0) / max(1.0, x1 - x0), 0, 1) + np.where(_hash(idx, i, seed + 3) > 0.55, 1, 0))
        run = (vn(XX / 2.2, 0 * XX + i, 1.0, seed + 40 + i) > 0.6) & (XX >= x0) & (XX <= x1) & on
        for dy, k in ((0, 1.0),):
            here = run & (YY == row + dy) & (vn(XX / 1.3, YY, 1.0, seed + 50 + i) < k + 0.25)
            T.put(here, 'vt_pine', whole(np.where(_hash(XX, YY, seed + 60) > 0.5, 4.4, 3.0), 2))
    if gullies:
        low = T.gully & (YY > max(p[1] for g in gullies for p in g) - 9) & (vn(XX / 1.5, YY / 1.5, 1.0, seed + 62) > 0.68)
        T.put(low, 'vt_pine', whole(np.where(_hash(XX, YY, seed + 63) > 0.5, 3.8, 2.6), 2))
    for x, y, w, kind in tufts:
        if kind == 3:
            # a few small spruce standing on the ledge, of unlike heights
            for dx in range(w):
                for dy in range(2 if 0 < dx < w - 1 else 1):
                    xx, yy = int(x + dx), int(y - dy)
                    if 0 <= xx < N and 0 <= yy < N and on[yy, xx]:
                        T.dot(xx, yy, 'vt_pine', 4.6 if (dx >= w // 2) == (SIDE > 0) else 3.2)
            continue
        # a maple shrub: a low rounded clump, lit on the sun's side
        for dx in range(w):
            for dy in range(2 if 0 < dx < w - 1 else 1):
                xx, yy = int(x + dx), int(y - dy)
                if 0 <= xx < N and 0 <= yy < N and on[yy, xx]:
                    T.dot(xx, yy, CROWN_RAMP[kind], 6.6 if (dx >= w // 2) == (SIDE > 0) else 4.4)
    return on


def line_mask(x0, y0, x1, y1):
    on = np.zeros((N, N), bool)
    for x, y in pk.line(int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))):
        if 0 <= x < N and 0 <= y < N:
            on[y, x] = True
    return on


def talus(T, on, seed=27):
    """The broken rock fans at a cliff's foot, half grown over: grey blocks with lit tops among birch and maple scrub."""
    n = vn(XX / 1.5, YY / 1.2, 1.0, seed)
    blk = _hash(np.floor(XX / 2.0), np.floor(YY / 1.5), seed + 1)
    T.put(on, ROCK, whole(4.2 + 2.0 * (blk - 0.5) + 0.8 * (n - 0.5), 2))
    T.put(on & (n > 0.62), 'vt_butter', whole(4.6 + 1.0 * (blk > 0.5), 2))
    T.put(on & (n < 0.25), 'vt_orange', whole(3.8 + 1.2 * (blk > 0.5), 2))


def lake(T, region, stops, seed=33):
    """The lake's own deep blue, (row, step) stops, a little paler far off where it takes the haze."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(region, 'vt_lake', whole(s + 0.3 * (vn(XX / 6.0, YY / 1.5, 1.0, seed) - 0.5), 4))


def shore_rows(region):
    """The first water row of each column (N where a column has none)."""
    out = np.full(N, N)
    for x in range(N):
        ys = np.nonzero(region[:, x])[0]
        if len(ys):
            out[x] = ys[0]
    return out


def mirror(im, T, region, seed=41):
    """The still lake's mirror, laid on the coloured picture. In each column everything above its own shore row is turned over below it; each row slides sideways on the swell (more toward
    us) and is softened along its length (more toward us), so the sky's mirror in the middle is a soft broken lane of varying width, never a straight-edged wedge. The cliffs' and forest's mirrors
    fill most of the lake, mixed toward its deep blue and more with depth; toward us they break into broad ragged bands where the lake's own blue half shows, calm and whole far off."""
    shore = shore_rows(region)
    water = colours('vt_lake', np.where(T.isa('vt_lake'), T.step, 5.0))
    sky_i = T.index('vt_day')
    m = im.copy()
    for y in range(N):
        cols = [x for x in range(N) if region[y, x] and 2 * int(shore[x]) - y - 1 >= 0]
        if not cols:
            continue
        near = float(np.clip((y - 33) / 30.0, 0, 1))
        shift = 4.0 * (float(vn(y / 1.6, 0.0, 1.0, seed + 1)) - 0.5) * (0.6 + 1.2 * near)
        row = np.zeros((N, 3))
        for x in cols:
            s = int(shore[x])
            ys = 2 * s - y - 1
            xs = int(np.clip(np.round(x + shift + 1.6 * (float(vn(x / 3.0, y / 1.2, 1.0, seed + 2)) - 0.5)), 0, N - 1))
            depth = (y - s) / 24.0
            src = im[ys, xs]
            a = (0.68 + 0.15 * depth) if T.name[ys, xs] == sky_i else min(0.85, 0.42 + 0.35 * depth)
            row[x] = src + (water[y, x] - src) * a
        w = 1 + int(round(2 * near))
        for x in cols:
            lo, hi = max(0, x - w), min(N, x + w + 1)
            ks = [k for k in range(lo, hi) if k in cols]
            c = row[ks].mean(0)
            band = float(vn(x / 11.0 + 0.3 * y, y / 1.4, 1.0, seed))
            if band > 0.80 - 0.32 * near:
                c = c + (water[y, x] - c) * 0.55
            m[y, x] = c
    return m


def soft_ripples(im, region, rows, seed=47):
    """A few soft ripple lines across the mirror, each (row, x0, x1): mixed a third toward the lake's shine, broken into long dashes, fading at their ends."""
    shine = colours('vt_lake', np.full((N, N), 7.0))
    for y, x0, x1 in rows:
        for x in range(x0, x1 + 1):
            if region[y, x] and vn(x / 2.5, float(y), 1.0, seed) > 0.3:
                k = 0.34 * min(1.0, (x - x0 + 1) / 3.0, (x1 - x + 1) / 3.0)
                im[y, x] = im[y, x] + (shine[y, x] - im[y, x]) * k
    return im


def stirred(im, region, at, length=16, seed=49):
    """Where the canoe has passed, its wake breaks the mirror: a widening wedge behind the stern, the reflection there mixed half toward the lake's blue in short broken dashes."""
    x, wl = at
    blue = colours('vt_lake', np.full((N, N), 4.8))
    for j in range(1, length):
        for dy in range(-1, 2 + int(j * 0.2)):
            xx, yy = x - j, wl + dy
            if 0 <= xx < N and 0 <= yy < N and region[yy, xx] and _hash(float(xx), float(yy), seed) > 0.25 + 0.03 * j:
                im[yy, xx] = im[yy, xx] + (blue[yy, xx] - im[yy, xx]) * 0.5
    return im


# ---- the canoe: bow to the right, high at the bow, 16 px long (3.2 px a metre). r R hull (shade, lit), g gunwale, d its dark waterline. Paddlers 2 px wide, 4 rows: k hair, s skin, c lit cheek,
# y Y yellow life jacket, t T teal life jacket
CANOE = {True: ['...............R',
                'R.............Rg',
                'gggggggggggggggR',
                'rRRRRRRRRRRRRRr.',
                '.rrrrrrrrrrrrr..'],
         False: ['.............R',
                 'R...........Rg',
                 'gggggggggggggR',
                 'rRRRRRRRRRRRr.',
                 '.rrrrrrrrrrr..']}
CANOE_INK = dict(r=('vt_cloth_red', 2.6), R=('vt_cloth_red', 4.2), g=('vt_cloth_red', 6.4))
SEATS = {True: (3, 10), False: (3, 9)}
PADDLER = {'stern': ['kk',
                     'ks',
                     'yY',
                     'yY'],
           'bow': ['kk',
                   'kc',
                   'tT',
                   'tT']}
PADDLER_INK = dict(k=('vt_hair', 1.2), s=('vt_skin', 3.6), y=('vt_cloth_yellow', 3.6), Y=('vt_cloth_yellow', 5.4),
                   c=('vt_skin', 7.6), t=('vt_cloth_teal', 2.8), T=('vt_cloth_teal', 4.8))
# a stroke of four poses (two poses each): (top hand dx, dy over the gunwale; blade dx, dy under the waterline), from the paddler's front column
STROKE = [(1, -3, -2, 1), (1, -3, -3, 1), (0, -3, -4, 1), (1, -2, 0, -1)]


def paddle(T, x0, y0, x1, y1, wl, far):
    """A paddle from the top hand (x0, y0) to the blade (x1, y1): pale wood, the blade's two pixels darker under water. far: the bow paddler's, on the far side, shown above the gunwale only."""
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(n):
        t = i / max(1, n - 1)
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        if far and round(y) >= wl - 2:
            continue
        wet = round(y) >= wl
        T.dot(x, y, 'vt_weathered', (2.4 if wet else 6.4) if i >= n - 2 else 7.6)


def canoe(T, art, x, wl, p, rest):
    """The canoe with its waterline row `wl` and its two paddlers; p: the pose; rest: paddles lifted across the gunwales to watch."""
    rows = CANOE[art]
    T.sprite(rows, x, wl, CANOE_INK)
    gun = wl - 2                      # the gunwale's row
    for who, sx in zip(('stern', 'bow'), SEATS[art]):
        T.sprite(PADDLER[who], x + sx, gun - 1, PADDLER_INK)
        cx = x + sx + 1
        if rest:
            continue
        k = STROKE[((p // 2) + (1 if who == 'bow' else 0)) % len(STROKE)]
        paddle(T, cx + k[0], gun + k[1], cx + k[2], wl + k[3], wl, who == 'bow')
    if rest:
        for i in range(-1, 6):
            T.dot(x + SEATS[art][0] + 2 + i, gun, 'vt_weathered', 7.6 if i < 4 else 6.2)
    # the hull's own dark reflection, a row under the waterline
    for i in range(1, len(rows[0]) - 2):
        T.dot(x + i, wl + 1, 'vt_lake', 2.2)


def wake(T, x, wl, p, length=14, seed=61):
    """A short wake behind the stern: two thin pale lines spreading back, broken into dashes that run back half a column a pose (16 columns a loop)."""
    for side, slope in ((-1, 0.0), (1, 0.18)):
        for j in range(1, length):
            y = wl + (1 if side > 0 else 0) + slope * j
            if ((j - p // 2) % 8) < 3 or (j > length - 5 and _hash(float(j), float(side), seed) > 0.5):
                continue
            T.dot(x - j, y, "vt_lake", 8.0 - 0.18 * j)


# ---- the peregrine, a slim falcon about 7 px across: K dark head and moustache, S slate wings and back, b barred grey, P pale front. Every pose is drawn facing right and mirrored for the left.
FALCON = {
    # gliding, seen from below as it crosses: long pointed wings leaving the shoulders to both sides in a shallow V, the far one a little shorter, the dark head forward on the side it flies to
    'glide': ['S.......S',
              '.SS...SS.',
              '..SSbKK..'],
    # a wingbeat: the wings flatter, tips swept back
    'beat': ['.........',
             'SS....SS.',
             '..SSbKK..'],
    # wings half folded, tipping over into the stoop
    'half': ['SS......',
             '.SSS....',
             '..bSSPK.',
             '...SS.KK',
             '..S.....'],
    # the stoop: a tucked teardrop diving steeply down, head lowest
    'stoop': ['.S..',
              'SS..',
              'SSb.',
              '.SP.',
              '.KP.',
              '..K.'],
    # pulling out: the body levelling, wings half open and swept back
    'pull': ['.SS.....',
             '...SS...',
             'bbbSSSPK',
             '..SS....'],
}
FALCON_INK = dict(K=('vt_steel', 0.6), S=('vt_steel', 2.0), b=('vt_steel', 3.2), P=('vt_steel', 4.2))


def falcon(T, name, facing, x0, y0):
    rows = FALCON[name]
    w = max(len(r) for r in rows)
    for j, row in enumerate(rows):
        row = row.ljust(w, '.')
        if facing < 0:
            row = row[::-1]
        for i, ch in enumerate(row):
            if ch in FALCON_INK:
                T.dot(x0 + i, y0 + j, *FALCON_INK[ch])


def glide(a, b, n, name='glide', facing=1, beats=()):
    """n poses gliding evenly from a to b (top-left corners), a wingbeat at the listed steps."""
    return [('beat' if i in beats else name, facing, int(round(a[0] + (b[0] - a[0]) * i / max(1, n - 1))), int(round(a[1] + (b[1] - a[1]) * i / max(1, n - 1)))) for i in range(n)]


def near_canopy(T, billows, ramp, seed=0):
    """The treetops of the bluff we stand on, at a bottom corner: a dark crown body, then overlapping billows lit at their upper right."""
    body = np.zeros((N, N), bool)
    for x, y, r in billows:
        body |= np.hypot((XX - x) / 1.1, YY - y) < r * 0.95
    T.put(body, ramp, whole(1.6 + 0.8 * vn(XX, YY, 2.0, seed), 2))
    for i, (x, y, r) in enumerate(billows):
        u, v = (XX - x) / (r * 1.1), (YY - y) / r
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.12 * np.sin(5 * turn + 1.7 * i + seed) - 0.07 * np.sin(9 * turn + i)
        lit = np.hypot(u - 0.5 * SIDE, v + 0.55)
        tone = np.select([lit < 0.5, lit < 0.9, lit < 1.3], [7.2, 5.8, 4.4], 2.8)
        T.put(d < 1, ramp, whole(tone + 0.5 * (float(_hash(x, y, seed + 7)) - 0.5), 2))


# ---- the plan of each version: shapes laid by hand (x, row)

PLAN = {
    True: dict(
        sky=[(0, 4.4), (10, 5.6), (20, 6.8), (34, 8.0)],
        far=([([(18, 25), (26, 23.5), (33, 24.5), (40, 23), (48, 26)], 7.0), ([(18, 28), (25, 27), (31, 28.5), (37, 27), (46, 29)], 5.8)], 33),
        hor=[(31, 29), (33, 28), (35, 26.5), (37, 25), (39, 24), (41, 22), (43, 20), (45, 17.5), (47, 15.5), (49, 14), (51, 13), (54, 12.5), (56, 12), (58, 12.5), (60, 13.5), (62, 13), (64, 12.5)],
        hor_cliff=[(34.5, 27.5), (37, 25.5), (40, 23.5), (42, 21.5), (44, 19), (46, 16.5), (48, 15), (50, 15.5), (50, 18.5), (48.5, 21.5), (46.5, 24.5), (44, 27.5), (41, 30), (38, 31.5), (35.5, 31)],
        hor_ribs=[(38, 24, 37, 32), (42, 21, 41, 30), (46, 17, 45, 27)],
        hor_base=[3.0, 2.6, 3.3, 2.8],
        hor_cracks=[(39.5, 25, 39, 30), (44, 20, 43.5, 27), (48, 17, 47.5, 22)],
        hor_ledges=[(36, 30, 47, 22.5)],
        pis=[(0, 13), (2, 10.5), (4, 8.5), (6, 6.5), (8, 5), (10, 4), (12, 3.5), (14, 4), (15.5, 5), (17, 6.5), (18, 8), (19.5, 9), (20.5, 11), (22, 12), (23, 14.5), (24.5, 15.5),
             (25.5, 18), (27, 19), (28, 21.5), (29.5, 23), (30.5, 26), (31.5, 28), (32, 29)],
        pis_cliff=[(13, 0), (34, 0), (34, 30), (30, 32.5), (26, 34), (22, 35.5), (18, 37), (13, 38.5), (10, 38), (8, 34), (7, 28), (6.5, 22), (8, 16), (9.5, 11), (11.5, 7)],
        pis_ribs=[(14, 4, 11, 38), (19, 9, 18, 37), (23.5, 14, 23, 35.5), (28, 21, 27.5, 34)],
        pis_base=[6.0, 7.2, 6.2, 7.4, 6.4],
        pis_gullies=[[(12, 6), (11, 12), (11.5, 17), (9.5, 24), (10, 30), (9, 36)], [(20, 10), (18.5, 15), (19, 20), (17, 26), (17.5, 31), (16, 37)],
                     [(27, 19), (26, 24), (26.5, 28), (24.5, 34)], [(18.8, 18), (21.5, 24), (22, 29), (21, 35)]],
        crest=(6, 33, 4.5, 1.0, (9, 12, 15, 18, 22, 25)),
        pis_ledges=[(7, 22, 19, 20), (10, 28, 26, 26.5), (14, 33, 30, 31)],
        talus=[(13, 38.5), (18, 37), (22, 35.5), (26, 34), (30, 32), (31.5, 33), (26, 35.8), (21, 38.2), (16, 40.2)],
        shore_l=[(0, 47), (6, 45), (12, 42.5), (18, 40.5), (24, 38), (28, 35), (31, 32.5)],
        shore_r=[(33, 32.5), (36, 33.5), (41, 35), (47, 37), (53, 39), (58, 40.5), (64, 42)],
        lake=[(32, 6.0), (36, 5.4), (44, 4.8), (64, 4.2)],
        canopy=[(dict(billows=[(1, 58, 5), (6, 62, 4), (11, 65, 4), (-1, 52, 4), (4, 55, 3)], ramp='vt_orange', seed=3)),
                (dict(billows=[(62, 57, 5), (57, 62, 4), (64, 63, 4), (52, 65, 3), (60, 52, 3)], ramp='vt_scarlet', seed=5))],
        ripples=[(38, 34, 46), (43, 6, 22), (47, 38, 56), (51, 8, 20), (57, 26, 44), (61, 44, 58)],
        canoe=(25, 53),
        path=(glide((13, 16), (19, 18), 10, beats=(3, 7))
              + [('half', 1, 20, 20), ('half', 1, 21, 22)]
              + [('stoop', -1, 22, 24), ('stoop', -1, 21, 26), ('stoop', -1, 21, 28), ('stoop', -1, 21, 30)]
              + [('pull', 1, 22, 32), ('pull', 1, 25, 31)]
              + glide((26, 30), (27, 27), 4)
              + [('beat', -1, 25, 26)]
              + glide((23, 25), (14, 16), 9, facing=-1, beats=(4,)))),
    False: dict(
        sky=[(0, 4.6), (4, 5.2), (26, 6.6), (45, 7.8)],
        far=([([(22, 29), (30, 28), (36, 29), (44, 28.5)], 7.0), ([(20, 31), (30, 31), (40, 31.5)], 5.8)], 36),
        hor=[(32, 33), (34, 31.5), (36, 30.5), (38, 29), (40, 27.5), (42, 26.5), (44, 25.5), (45.5, 23), (46.5, 20.5), (48, 18.5), (49, 17), (51, 15.5), (54, 14.5), (57, 14), (60, 15), (62, 15.5), (64, 15)],
        hor_cliff=[(36, 30.5), (39, 28.5), (42, 26), (44, 23.5), (46, 20.5), (48, 18), (50, 17), (51, 19.5), (50, 23), (48, 26.5), (45, 30), (42, 33), (39, 34.5), (36.5, 34)],
        hor_ribs=[(40, 27, 39, 35), (44, 23, 43, 32), (48, 19, 47, 28)],
        hor_base=[3.0, 2.6, 3.3, 2.8],
        hor_cracks=[(41.5, 27, 41, 32), (46, 21, 45.5, 28)],
        hor_ledges=[(37, 33, 49, 24)],
        pis=[(0, 9), (2, 8), (4, 7.5), (6, 8), (7.5, 9), (9, 10.5), (10.5, 12), (12, 13), (13.5, 15), (15, 17), (16, 19.5), (17, 22.5), (18, 25), (20, 25.5), (22, 26), (24, 27), (26, 28), (27, 28.5),
             (29, 30), (31, 32), (32, 33)],
        pis_cliff=[(3, 0), (34, 0), (34, 33.5), (30, 36), (24, 38), (18, 40), (12, 42), (6, 43.5), (2, 44), (0, 44), (0, 12), (2, 9)],
        pis_ribs=[(3, 9, 1, 44), (8, 9.5, 7, 43), (13, 14, 12.5, 41.5), (19, 22, 18.5, 39.5), (25, 27, 24.5, 38)],
        pis_base=[6.2, 7.2, 6.0, 7.4, 6.4, 7.0],
        pis_gullies=[[(13, 14), (12, 20), (12.5, 26), (11, 32), (11.5, 38), (10.5, 43)], [(18, 25), (17, 31), (17.5, 35), (16, 40)],
                     [(26, 28), (25, 33), (23.5, 38)], [(12.3, 23), (14.5, 29), (15, 36)]],
        crest=(0, 33, 3.5, 0.8, (1, 4, 7, 10, 13)),
        pis_ledges=[(0, 25, 16, 22.5), (2, 31, 22, 28.5), (4, 37, 28, 34.5)],
        talus=[(4, 44), (12, 42.5), (18, 40.5), (24, 38.5), (30, 36.2), (31.5, 37), (24, 40.5), (16, 43), (8, 45.5), (2, 46)],
        shore_l=[(0, 49), (8, 47), (16, 44), (24, 41), (29, 38), (31, 35.5)],
        shore_r=[(33, 35.5), (38, 37), (46, 40), (54, 43), (64, 46)],
        lake=[(35, 6.0), (40, 5.4), (48, 4.8), (64, 4.2)],
        canopy=[(dict(billows=[(1, 61, 4), (6, 64, 4), (-1, 56, 3)], ramp='vt_orange', seed=3)),
                (dict(billows=[(62, 60, 4), (57, 64, 3), (64, 65, 4)], ramp='vt_scarlet', seed=5))],
        ripples=[(41, 34, 46), (46, 8, 22), (50, 40, 54), (60, 26, 42)],
        canoe=(25, 56),
        path=(glide((1, 15), (1, 19), 8, beats=(3,))
              + [('half', 1, 1, 20), ('half', 1, 2, 22)]
              + [('stoop', -1, 4, 25), ('stoop', -1, 6, 27), ('stoop', -1, 8, 29), ('stoop', -1, 9, 31)]
              + [('pull', 1, 11, 34), ('pull', 1, 14, 34)]
              + glide((17, 33), (23, 32), 4)
              + [('beat', -1, 22, 31)]
              + glide((20, 29), (4, 29), 6, facing=-1, beats=(3,))
              + glide((1, 29), (1, 16), 5))),
}
for _v in PLAN.values():
    assert len(_v['path']) == BEATS, len(_v['path'])

# the story by pose: the paddlers lift their paddles to watch the stoop
REST = range(12, 22)
_STILL = {}


def still(art):
    """The still picture of a version, as tones and as colour with the lake's mirror laid on."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    far_hills(T, *P['far'])
    wl_l, wl_r = curve(P['shore_l'], XX), curve(P['shore_r'], XX)
    water = ((XX <= 31) & (YY >= np.round(wl_l))) | ((XX >= 33) & (YY >= np.round(wl_r))) | ((XX == 32) & (YY >= np.round(min(wl_l[0, 31], wl_r[0, 33]))))
    # Mount Hor: dark spruce high, colour low, its cliff band in shade
    hor = below(P['hor']) & (XX >= 31) & ~water
    top_h = min(y for _, y in P['hor'])
    band = poly(P['hor_cliff']) & hor
    foot_b = np.where(band.any(0), N - 1 - np.argmax(band[::-1], 0), N)
    under_h = hor & ~band & ((YY > foot_b[None]) | (YY >= np.round(wl_r) - 9))
    woods(T, hor, top_h, top_h + 30, seed=11, spruce=(0.6, 0.3), mix=(0.2, 0.55), haze=1.0, r=(0.9, 0.6), cell=(3.0, 2.2))
    woods(T, under_h, top_h + 10, top_h + 28, seed=13, spruce=(0.2, 0.06), mix=(0.32, 0.78), haze=0.3, r=(1.0, 0.7), cell=(3.0, 2.2))
    cliff(T, band, P['hor_ribs'], P['hor_ledges'], 'vt_granite', P['hor_base'], 0.8, 1.2, seed=23, cracks=P['hor_cracks'])
    # Mount Pisgah: forest on its shoulder, its long cliff in the sun, talus and colour at its foot
    pis = below(P['pis']) & (XX <= 32) & ~water
    top_p = min(y for _, y in P['pis'])
    woods(T, pis, top_p, top_p + 40, seed=17, spruce=(0.65, 0.12), mix=(0.25, 0.65), haze=1.0, r=(0.9, 0.7), cell=(3.0, 2.2))
    face = poly(P['pis_cliff']) & pis
    cliff(T, face, P['pis_ribs'], P['pis_ledges'], ROCK, P["pis_base"], 2.4, 2.4, seed=21, gullies=P['pis_gullies'])
    # a ragged forested crest along the summit and the top of the cliff, spruce standing up against the sky
    x0, x1, d0, d1, spires = P['crest']
    top = curve(P['pis'], XX)
    deep = d0 + (d1 - d0) * np.clip((XX - x0) / max(1.0, x1 - x0), 0, 1) + 1.6 * (vn(XX / 2.0, 0 * XX, 1.0, 71) - 0.5)
    cap = pis & (YY < top + deep)
    woods(T, cap, top_p, top_p + 60, seed=19, spruce=(0.75, 0.5), mix=(0.25, 0.7), haze=0.5, r=(0.9, 0.5), cell=(2.6, 2.0))
    for i, sx in enumerate(spires):
        spire(T, sx, float(curve(P['pis'], np.array([float(sx)]))[0]) + 1.5, 2.5 + 1.5 * float(_hash(sx, i, 73)), None, 0.5)
    tal = poly(P['talus']) & pis & ~face
    talus(T, tal)
    lake(T, water, P['lake'])
    for c in P['canopy']:
        near_canopy(T, **c)
    near = T.isa('vt_orange', 'vt_scarlet') & (YY >= 50)
    water &= ~near
    uncross(T)
    im = np.zeros((N, N, 3))
    T.lay(im)
    # the mountains 4 to 5 km off take a little of the air's blue haze, more toward their tops
    mount = (hor | pis) & ~near
    rock = face | band
    im = veil(im, np.where(mount, np.where(rock, 0.16, 0.30) - 0.004 * YY, 0.0), ramp='vt_haze', step=6.0, most=1.0, levels=6)
    im = mirror(im, T, water)
    im = soft_ripples(im, water, P['ripples'])
    im = stirred(im, water, P['canoe'])
    T.water = water
    _STILL[art] = (T, im)
    return _STILL[art]


def scene(art, p=0):
    """The moving things of a pose, as tones over nothing: the wake, the canoe and the falcon."""
    P = PLAN[art]
    T0, _ = still(art)
    S = Tones()
    x, wl = P['canoe']
    wake(S, x, wl, p)
    canoe(S, art, x, wl, p, p in REST)
    falcon(S, *P['path'][p])
    return S


def frame_at(p, art):
    _, im = still(art)
    im = im.copy()
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'willoughby')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(46, 101)) >= 4.55
    skies = {'willoughby afternoon': [(y, pk.shade('vt_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
