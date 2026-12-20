"""burlington-boardwalk: wooden swings on a lakeside boardwalk in Burlington at dusk, sailboats on moorings, a cellist, mountains going violet; Vermont, on a 64x64 LED panel.

The picture. Dusk on the Burlington waterfront, looking west across Lake Champlain. The sun has gone down behind the Adirondacks, which stand across the water in three violet layers
against a sky that runs from deep blue overhead through rose to orange along the far shore. A wide wooden boardwalk runs away from us to the right along the lake's edge, its boards running
with it, and along its edge stand wooden bench swings in a row, evenly spaced: low, wide frames of warm timber, two stout posts under a beam with two slats laid over it like a small
pergola (no braces), each with a slatted bench hung on two short chains, its seat at knee height, facing the lake; the frames stand against the mountains and the water. On the near
swing two people sit at its ends, seen from behind in plain modern clothes, each holding the chain on their side; the next swing waits at the edge of the picture. Between the swings a
boardwalk lamp burns steady and warm and throws a pool of light on the boards, and in it a cellist sits on a stool playing, the cello between their knees: a figure-8 body, the neck
rising past their head to the scroll, the endpin down to the boards, and the bow nearly level across the strings at its waist. Out on the lake, with water between them and the far
shore, a few sailboats lie on their moorings, all to one breeze: dark hulls with a pale sheer line and a raised bow, masts bare and taller than the hulls are long, booms low with the
sails furled under covers, anchor lights lit at the mastheads. The lake mirrors the afterglow in broad ragged bands, with the mountains' violet mirror under the far shore.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the swing hangs at the middle of its swing, the bow on the strings. The two on the swing swing
gently out toward the lake and back, twice a loop, the chains leaning with them, while the cellist plays two slow strokes, down-bow and up-bow; the lamps and the boats' lights stay
steady. It ends as it began.

The face. The blue sky holds the clock and the date in the series' light pair; the horizon is low, so the afterglow, the mountains, the swings and the cellist all lie below row 28:
the art's own world through a shorter lens, and nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). One pinhole camera per version, the eye 1.6 m over the boards. A swing frame is 2.5 m high and 2.8 m wide, its bench 2.3 m wide with its seat at 0.45 m
and its back to 0.85 m; the chains hang 1.4 m and the bench sways 0.35 m each way. Everyone is at one scale: art 10 to 12.5 px a metre across the near swing, so a seated rider shows
6 rows (head, neck, shoulders) over the bench's back, and the cellist, as near, 12.5 px a metre, 17 rows seated with the scroll; face 7.3 to 8.8 px a metre, the cellist 12 rows.
Moored boats 5 to 9 px long, each mast a row or more taller than its hull is long.

Ramps: the series' vt_* from the opener (covered_bridge_brook.py), and vt_burlington_sky (the dusk sky, blue to orange), vt_burlington_ridge (the Adirondacks going violet),
vt_burlington_water (the lake under the dusk sky) and vt_burlington_wood (the boardwalk and the swings' timber, from dusk shade to lamplit honey). Helpers from the opener: `Tones`, `poly`,
`uncross`, `inks`, `curve`, `veil`, `vn`, `ease`, `whole`, `colours`, `beat`, `line_mask`. This design's: `Camera` and `Shore` (the boardwalk's edge in metres), `sky`, `ridges`, `lake`
(the sky's and the mountains' mirror in ragged level bands), `BOATS` and `boats` (sailboats on moorings, mast and boom an L, each with its mirror), `deck`, `pool` and `lamp_post`, `frame`, `swing_rows`,
`seated` and `swing` (a bench swing that sways by whole pixels, its riders holding the chains), `RIDERS`, `PLAYER`, `CELLO`, `BOW`, `LEFT_HAND`, `STROKE` and
`cellist`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'burlington-boardwalk'
FRAMES, SPEED = 48, 200
META = {"title": "Waterfront Swings", "category": "creative",
        "description": "Wooden bench swings on the Burlington waterfront boardwalk at dusk, two people swinging gently, a cellist playing under a warm lamp, sailboats on their moorings and the Adirondacks going violet across Lake Champlain. "
                       "#vermont #autumn #pixelart"}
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
    # ---- Burlington's waterfront at dusk
    # the dusk sky over the lake, blue overhead to orange where the sun went down: navy (0-1), blue (2-3), periwinkle (4-5), dusty rose (6), orange (7-8), gold (9-10)
    'vt_burlington_sky': pk.make_ramp(['#0E1640', '#22347A', '#4A5A9E', '#B06E8C', '#F08C58', '#FFC878']),
    # the Adirondacks going violet against the afterglow: ink violet (0-2), violet (3-5), lilac (6-8), pale lilac (9-10)
    'vt_burlington_ridge': pk.make_ramp(['#140F2E', '#241A48', '#3A2862', '#56387C', '#7C5496', '#A87CB2']),
    # the lake under the dusk sky, a step darker than the sky it mirrors: ink blue (0-2), blue (3-4), lilac (5), rose (6), orange (7-8), gold (9-10)
    'vt_burlington_water': pk.make_ramp(['#0A0E2C', '#18245A', '#33428A', '#8A6286', '#E07E58', '#FFBC70']),
    # the boardwalk's boards and the swings' timber: violet shade (0-2), brown (3-4), lamplit honey (5-7), pale where the lamp falls full (8-10)
    'vt_burlington_wood': pk.make_ramp(['#140E1E', '#2A1E30', '#4A3238', '#7A5032', '#BE8644', '#F2CC84']),
})
FINE = ('vt_day', 'vt_overcast', 'vt_dusk', 'vt_night', 'vt_haze', 'vt_lake', 'vt_brook', 'vt_sunset_water', 'vt_burlington_sky', 'vt_burlington_water')      # ramps laid in quarter steps; the others in half steps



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


def line_mask(x0, y0, x1, y1):
    on = np.zeros((N, N), bool)
    for x, y in pk.line(x0, y0, x1, y1):
        if 0 <= x < N and 0 <= y < N:
            on[y, x] = True
    return on




# ---- the camera, in metres: a pinhole at the eye looking along +z, x to the right; heights h are over the boardwalk's deck, the eye EYE m above it

class Camera:
    EYE = 1.6

    def __init__(self, f, H, cx=31.5):
        self.f, self.H, self.cx = f, H, cx

    def at(self, x, h, z):
        """(column, row) of a world point."""
        return self.cx + self.f * x / z, self.H - self.f * (h - self.EYE) / z

    def per(self, z):
        """px a metre at depth z."""
        return self.f / z


class Shore:
    """The boardwalk's lake edge: a straight line through (X, Z) running away from us to the right at `phi` degrees; s along it, `back` inland from it (toward us). The swings face the lake,
    their beams along the edge."""

    def __init__(self, X, Z, phi):
        a = np.radians(phi)
        self.o = np.array([X, Z])
        self.d = np.array([np.cos(a), np.sin(a)])
        self.n = np.array([-np.sin(a), np.cos(a)])       # toward the lake

    def place(self, s, back, out=0.0):
        """World (x, z) of a point s along the edge, `back` inland, then `out` toward the lake (a swing's sway)."""
        return self.o + s * self.d + (out - back) * self.n


# ---- the sky, the Adirondacks and the lake

def sky(T, stops, glow=None):
    """The dusk sky from (row, step) stops on vt_burlington_sky, in quarter steps; glow: (column, row, reach across, reach up, lift), the afterglow where the sun went down."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, rx, ry, up = glow
        s = s + up * np.exp(-((XX - x) / rx) ** 2 - ((YY - y) / ry) ** 2)
    T.sky_step = np.clip(s, 0, 9.75)
    T.put(YY < N, 'vt_burlington_sky', whole(T.sky_step, 4))


def ridges(T, layers, H):
    """The Adirondacks across the lake, farthest first: each a skyline of (x, row) points, notched by noise, at one step, a little paler toward its foot where the lake's haze lies. Returns each
    layer's top row by column, for the mirror."""
    tops = []
    for i, (line, step) in enumerate(layers):
        top = np.round(curve(line, XX[0]) + 1.0 * (vn(XX[0], 0 * XX[0] + 3 * i, 4.5, 60 + i) - 0.5))
        on = (YY >= top[None, :]) & (YY <= H)
        T.put(on, 'vt_burlington_ridge', whole(step + 0.08 * np.clip(YY - top[None, :], 0, 12), 2))
        tops.append(top)
    return tops


def lake(T, P, tops, water, seed=5):
    """The lake from the far shore to the boardwalk's edge. Each pixel mirrors the sky at the row as far above the horizon as it lies below it (a step darker and bluer, on vt_burlington_water),
    so the afterglow lies in the water under the glow and the blue overhead nearer us; under the far shore lies the mountains' violet mirror, as deep as they are high. Everything is broken into
    level bands two to four rows deep whose ends wander, so no closed shape forms and the mirror reads as broad ragged bands."""
    H = P['cam'][1]
    dy = YY - H
    src = np.clip(H - dy * P['mirror'], 0, H)
    sk = np.interp(src, np.arange(N), T.sky_step[:, 0])
    gx, gy, rx, ry, up = P['glow']
    sk = sk + up * np.exp(-((XX - gx) / (rx * 1.1)) ** 2 - ((src - gy) / ry) ** 2)
    s = sk - P['darker'] - 0.06 * np.clip(dy, 0, 40)
    band = np.zeros((N, N))
    y, k = H + 1, 0
    while y < N:
        thick = 2 + int(3 * float(_hash(k, 1, seed)))
        amp = (0.8 if k % 2 else -0.7) * (0.6 + 0.6 * float(_hash(k, 2, seed)))
        keep = vn(XX + 13 * k, 0 * XX + k, 7.0 + 3 * float(_hash(k, 3, seed)), seed + k) > 0.42
        here = (YY >= y) & (YY < y + thick)
        band = np.where(here & keep, amp, band)
        y += thick
        k += 1
    T.put(water, 'vt_burlington_water', whole(np.clip(s + band, 0.5, 9.5), 4))
    # the mountains' mirror: under each layer, as many rows as the layer stands high times the mirror's squash, in its own violet a step darker, broken where a band runs pale
    for i, top in enumerate(tops):
        hgt = np.clip(H - top, 0, None)[None, :] * P['mirror']
        on = water & (dy >= 1) & (dy <= hgt) & ~((band > 0.5) & (dy > 0.45 * hgt))
        st = P['ridges'][i][1] - 0.8 + 0.5 * (band < -0.3)
        T.put(on, 'vt_burlington_ridge', whole(st + 0 * XX, 2))
    T.put(water & (YY == H + 1) & (vn(XX, 0 * XX, 4.0, seed + 40) > 0.5), 'vt_burlington_water', 7.0)


# ---- sailboats on moorings, hand-drawn, bow to the left (they all lie to one breeze): a dark hull with a raised bow and an upright stern, a pale sheer line along its top, a small cabin, the
# mast taller than the hull is long and bare, the boom low and leaving the mast aft only, so mast and boom make an L and never a cross, the furled sail under its cover along the boom, and
# the anchor light at the masthead. m mast, b boom, C the sail's cover, c cabin, S the sheer, h hull, a the anchor light
BOATS = {
    'big': ['......a........',
            '......m........',
            '......m........',
            '......m........',
            '......m........',
            '......m........',
            '......m........',
            '......m........',
            '......m........',
            '......m........',
            '......m........',
            '......m........',
            '......m........',
            '......m........',
            '......mCCCCCC..',
            '......mbbbbbbb.',
            '....cccc.......',
            'S...cccc.......',
            '.SSSSSSSSSSSSSS',
            '..hhhhhhhhhhhhh',
            '....hhhhhhhhhh.'],
    'mid': ['....a......',
            '....m......',
            '....m......',
            '....m......',
            '....m......',
            '....m......',
            '....m......',
            '....m......',
            '....m......',
            '....m......',
            '....mCCCC..',
            '....mbbbbb.',
            'S..ccc.....',
            '.SSSSSSSSSS',
            '..hhhhhhhhh',
            '...hhhhhhh.'],
    'trim': ['....a....',
             '....m....',
             '....m....',
             '....m....',
             '....m....',
             '....m....',
             '....m....',
             '....m....',
             '....mCCC.',
             '....mbbbb',
             'S..cc....',
             '.SSSSSSSS',
             '..hhhhhhh',
             '...hhhhh.'],
    'tiny': ['.a...',
             '.m...',
             '.m...',
             '.m...',
             '.mC..',
             '.mbb.',
             'S.c..',
             '.SSSS',
             '..hhh'],
    'small': ['..a....',
              '..m....',
              '..m....',
              '..m....',
              '..m....',
              '..m....',
              '..m....',
              '..mCC..',
              '..mbbb.',
              'S.cc...',
              '.SSSSSS',
              '..hhhhh'],
}
BOAT_INK = dict(m=('vt_burlington_ridge', 8.4), b=('vt_burlington_ridge', 7.6), C=('vt_denim', 1.6), c=('vt_white', 3.0), S=('vt_white', 5.6), h=('vt_steel', 1.4),
                a=('vt_lamp', 9.0))


def boats(T, fleet, water):
    """Each boat at (kind, x, waterline row): the boat, then its mirror under it on the water: the hull a dark band two rows deep broken into lengths, the mast a broken pale thread half
    its height, and a short warm dash of the anchor light's mirror at its foot."""
    for kind, x, wl in fleet:
        rows = BOATS[kind]
        T.sprite(rows, x, wl, BOAT_INK)
        w = len(rows[0])
        hull = [i for i in range(w) if rows[-1][i] != '.' or rows[-2][i] != '.']
        for dy in (1, 2):
            for i in hull[dy - 1:len(hull) - dy + 1]:
                y = wl + dy
                if 0 <= x + i < N and y < N and water[y, x + i] and vn(float(x + i), float(y), 1.6, 3 + dy) > 0.28:
                    T.dot(x + i, y, 'vt_burlington_water', max(0.5, T.step[y, x + i] - (2.6 if dy == 1 else 1.6)))
        mx = x + rows[0].index('a')
        tall = len(rows) - 4
        for dy in range(3, 3 + tall // 2):
            y = wl + dy
            if y < N and water[y, mx] and (dy + wl) % 3 != 0:
                T.dot(mx, y, 'vt_burlington_ridge', 6.6)
        y = wl + 3 + tall // 2
        if y < N and water[y, mx]:
            T.dot(mx, y, 'vt_burlington_water', 8.0)


# ---- the boardwalk

def deck(T, cam, shore, seed=17):
    """The boardwalk below the horizon, from the lake's edge toward us: wide boards running along the edge (so their seams run away to the right), dusk-brown, darker toward us. Returns the
    deck's mask and the lake's."""
    H, f = cam.H, cam.f
    with np.errstate(divide='ignore', invalid='ignore'):
        z = np.where(YY > H, f * cam.EYE / (YY - H), np.inf)
    x = (XX - cam.cx) / f * z
    m = (x - shore.o[0]) * shore.n[0] + (z - shore.o[1]) * shore.n[1]       # metres toward the lake from the edge
    on = (YY > H) & (m < 0)
    board = np.floor(-m / 0.28)
    spacing = 0.28 / np.maximum(np.abs(np.gradient(m, axis=0)), 1e-6)       # rows between seams here
    seam = on & (np.diff(board, axis=0, prepend=board[:1]) != 0) & (spacing >= 3.0)
    tone = 5.4 - 0.025 * (YY - H) + 0.5 * (_hash(board, 0 * board, seed) - 0.5) + 0.3 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    T.put(on, 'vt_burlington_wood', whole(tone, 2))
    T.put(seam, 'vt_burlington_wood', whole(tone - 1.2, 2))
    # the edge: one dark row of the boards' end, the lake's light caught on its lip just above it
    edge = on & ~np.roll(on, 1, 0)
    T.put(edge, 'vt_burlington_wood', 1.4)
    T.deck_z, T.deck_m = z, m
    return on, (YY > H) & ~on


def pool(T, cx, cy, rx, ry, lift, only):
    """A lamp's warm pool on whatever lies under it (the deck, the posts): each pixel lifted along its own ramp, in whole half steps, fading out to the pool's edge."""
    d = np.hypot((XX - cx) / rx, (YY - cy) / ry)
    up = whole(lift * np.clip(1.15 - d, 0, 1) ** 1.5, 2)
    T.step = np.where(only & (d < 1.15), np.clip(T.step + up, 0, 9.5), T.step)


def lamp_post(T, cam, xz, tall=2.9):
    """A boardwalk lamp: a dark post, a lantern 2 px wide and 3 rows high of steady warm light, a dark cap over it, wider than the post only by its own glow."""
    x, z = xz
    cx, foot = cam.at(x, 0.0, z)
    _, top = cam.at(x, tall, z)
    cx, foot, top = int(round(cx)), int(round(foot)), int(round(top))
    for y in range(top + 3, foot + 1):
        T.dot(cx, y, 'vt_steel', 1.2)
    T.dot(cx, top - 1, 'vt_steel', 1.0)
    T.dot(cx + 1, top - 1, 'vt_steel', 1.0)
    for y in range(top, top + 3):
        T.dot(cx, y, 'vt_lamp', 8.0 if y > top else 7.0)
        T.dot(cx + 1, y, 'vt_lamp', 6.5 if y > top else 5.5)
    return cx + 0.5, top + 1, foot


# ---- the swings: low, wide frames of warm timber, two stout posts under a beam with two slats laid over it (a small pergola top), and a bench with a slatted back hung from the beam on two
# short chains, its seat at knee height, facing the lake. The frames stand against the mountains and the water, below the far ridges' tops.

FRAME = dict(width=2.8, tall=2.5, post=0.2, beam=0.22, seat=(0.45, 0.85), inset=0.24, back=0.5, over=0.18)


def frame(T, cam, shore, s0):
    """The frame: posts at s0 and s0 + width, `back` inland from the edge, warm timber lit on the side toward the lamp (their right); the beam across their tops; over it two slats a little
    longer than the beam, with the background showing between them."""
    F = FRAME
    A = shore.place(s0, F['back'])
    B = shore.place(s0 + F['width'], F['back'])
    tops = []
    for x, z in (A, B):
        c, foot = cam.at(x, 0.0, z)
        _, top = cam.at(x, F['tall'], z)
        w = max(2, int(round(F['post'] * cam.per(z))))
        x0 = int(round(c - w / 2))
        for xx in range(x0, x0 + w):
            tone = 5.2 if xx == x0 + w - 1 else 3.4
            for y in range(int(round(top)), int(round(foot)) + 1):
                T.dot(xx, y, 'vt_burlington_wood', tone)
        tops.append((x0, x0 + w - 1, top))
    (a0, a1, ta), (b0, b1, tb) = tops
    za, zb = A[1], B[1]
    da, db = F['beam'] * cam.per(za), F['beam'] * cam.per(zb)
    beam = poly([(a0, ta - 0.5), (b1 + 1, tb - 0.5), (b1 + 1, tb + db), (a0, ta + da)])
    T.put(beam, 'vt_burlington_wood', 3.6)
    T.put(beam & ~np.roll(beam, 1, 0), 'vt_burlington_wood', 5.4)
    T.put(beam & ~np.roll(beam, -1, 0), 'vt_burlington_wood', 2.6)
    # the two slats over the beam: each one row, one row apart, running past the posts at both ends
    oa, ob = F['over'] * cam.per(za), F['over'] * cam.per(zb)
    for k in (2, 4):
        xa, xb = a0 - oa, b1 + 1 + ob
        ya, yb = ta - 0.5 - k * 0.8, tb - 0.5 - k * 0.8 * zb / za
        slat = poly([(xa, ya), (xb, yb), (xb, yb + 1), (xa, ya + 1)])
        T.put(slat, 'vt_burlington_wood', 4.6 if k == 2 else 4.2)
    return A, B, tops


def swing_rows(cam, shore, s0, out):
    """The bench's screen shape at a sway `out` (metres toward the lake): its back as a quad from seat to back height, and each chain from its eye on the beam to the bench's end."""
    F = FRAME
    s1, s2 = s0 + F['inset'], s0 + F['width'] - F['inset']
    lo, hi = F['seat']
    pts = []
    for s, h in ((s1, hi), (s2, hi), (s2, lo), (s1, lo)):
        x, z = shore.place(s, F['back'], out)
        pts.append(cam.at(x, h, z))
    chains = []
    for s in (s1, s2):
        x, z = shore.place(s, F['back'])
        top = cam.at(x, F['tall'] - F['beam'], z)
        x2, z2 = shore.place(s, F['back'], out)
        bot = cam.at(x2, hi, z2)
        chains.append((top, bot))
    return pts, chains


def seated(cam, shore, s0, who, hidden):
    """Where each rider sits on a bench at rest: (fraction along the bench, sprite, ink) to (column, foot row, ink, rows, side), with `hidden` of their last rows behind the bench's back."""
    pts, _ = swing_rows(cam, shore, s0, 0.0)
    (xa, ya), (xb, yb) = pts[0], pts[1]
    out = []
    for frac, kind, ink in who:
        rows = RIDERS[kind]
        x = xa + frac * (xb - xa)
        y = ya + frac * (yb - ya)
        out.append((int(round(x - len(rows[0]) / 2)), int(round(y)) + hidden - 1, rider_ink(*ink), rows, -1 if frac < 0.5 else 1))
    return out


def swing(T, cam, shore, s0, out, riders=(), arm_row=4):
    """A bench swing at sway `out`: the chains from the beam to the bench's ends, each fixed by a bright eye at both ends; whoever sits on it, seen from behind, each holding the chain on their
    side; then the bench's slatted back over them, lit warm along its top rail. The bench moves by whole pixels: its shape is the rest shape, slid."""
    pts0, ch0 = swing_rows(cam, shore, s0, 0.0)
    pts, chains = swing_rows(cam, shore, s0, out)
    dx = int(round(np.mean([p[0] for p in pts]) - np.mean([p[0] for p in pts0])))
    back = poly([(x + dx, y) for x, y in pts0])
    lines = []
    for ((tx, ty), _), (_, (bx, by)) in zip(chains, ch0):
        x0, y0, x1, y1 = int(round(tx)), int(round(ty)), int(round(bx)) + dx, int(round(by))
        line = pk.line(x0, y0, x1, y1)
        for x, y in line:
            T.dot(x, y, 'vt_steel', 4.4)
        T.dot(x0, y0, 'vt_steel', 6.4)
        lines.append(line)
    for x, y, ink, rows, side in riders:
        T.sprite(rows, x + dx, y, ink)
        # the outer arm: a sleeve from the shoulder out to the chain, the hand on it
        ry = y - len(rows) + 1 + arm_row
        chain = lines[0 if side < 0 else 1]
        cx = [cx_ for cx_, cy_ in chain if cy_ == ry]
        if not cx:
            continue
        cx = cx[0]
        edge = x + dx - 1 if side < 0 else x + dx + len(rows[0])
        step = -1 if side < 0 else 1
        if abs(cx - edge) <= 5:
            for xx in range(edge, cx, step):
                T.dot(xx, ry, ink['c'][0], ink['c'][1] + 0.6)
            T.dot(cx, ry, 'vt_skin', ink['s'][1] + 0.6)
    T.put(back, 'vt_burlington_wood', 4.2)
    top = back & ~np.roll(back, 1, 0)
    T.put(top, 'vt_burlington_wood', 6.0)
    slat = back & np.roll(back, -1, 0) & ((YY.astype(int) - int(min(p[1] for p in pts0))) % 2 == 0)
    T.put(slat & ~top, 'vt_burlington_wood', 3.0)
    for (_, (bx, by)) in ch0:
        T.dot(int(round(bx)) + dx, int(round(by)), 'vt_steel', 6.4)
    return dx


# ---- people in plain modern clothes, with no drawn faces, at one scale with the swing. On the swing, seen from behind as they face the lake: a round head of hair, the near cheek in skin,
# the back of the neck, shoulders wider than the head and a little of the back; the bench's back hides the rest. a hair, s skin, c coat, C its lit edge
RIDERS = {
    'left': ['.aaa.',
             'saaa.',
             '.saa.',
             '..s..',
             'cCccc',
             'cCccc',
             'ccccc',
             'ccccc'],
    'right': ['.aaa.',
              '.aaas',
              '.aas.',
              '..s..',
              'ccccC',
              'ccccC',
              'ccccc',
              'ccccc'],
    'small_left': ['.aa.',
                   'saa.',
                   '.s..',
                   'cCcc',
                   'cccc',
                   'cccc'],
    'small_right': ['.aa.',
                    '.aas',
                    '..s.',
                    'ccCc',
                    'cccc',
                    'cccc'],
}


def rider_ink(skin, hair, cloth, cs, hr='vt_hair'):
    return dict(a=(hr, hair), s=('vt_skin', skin), c=(cloth, cs), C=(cloth, cs + 1.4))


# the cellist on a stool, three-quarter toward us, lit by the lamp on our left, and the cello laid over them: a figure-8 body (upper bout, a narrow waist, a wider lower bout), the neck
# rising past the cellist's head to the scroll, the endpin down to the boards between the feet. The left hand holds the neck; the right hand holds the bow at its frog, low on the left,
# and the bow crosses the strings at the cello's waist, nearly level (rising a little to the right, about 70 degrees to the neck), its tip only a little past the body, and never meets the neck.
# a hair, s skin, S lit skin, j jacket, J lit, t trousers, T lit, o shoe, w stool; cello: n neck and scroll, c body, C its lit side, d its dark edge, e endpin
PLAYER = {
    True: ['.....aaa.....',
           '....aaaaa....',
           '....aSssa....',
           '....aSssa....',
           '.....sss.....',
           '...JJjjjjj...',
           '..JJjjjjjjj..',
           '..Jjjjjjjjj..',
           '..Jjjjjjjjj..',
           '..Jjjjjjjjj..',
           '..JTTtttttt..',
           '.TTttttttttt.',
           '.Tt.......tt.',
           '.Tt.......tt.',
           '.Tt..w.w..tt.',
           '.Tt..w.w..tt.',
           '.oo..w.w..oo.'],
    False: ['...aa....',
            '..aSsa...',
            '...ss....',
            '.JJjjjj..',
            '.Jjjjjjj.',
            '.Jjjjjjj.',
            '.Jjjjjjj.',
            'TTtttttt.',
            'Tt.....tt',
            'Tt.w.w.tt',
            'Tt.w.w.tt',
            'oo.w.w.oo'],
}
CELLO = {
    True: (5, ['.....nn',
               '.....nn',
               '.....n.',
               '....n..',
               '....n..',
               '..dCcd.',
               '..dCcd.',
               '..dCcd.',
               '...ccd.',
               '...ccd.',
               '.dcccd.',
               '.dCcccd',
               '.dCcccd',
               '..dccd.',
               '....e..',
               '....e..']),
    False: (4, ['...n.',
                '...n.',
                '...n.',
                '..n..',
                '.dCd.',
                '.dCd.',
                '..cd.',
                'dccd.',
                'dCcd.',
                '.dd..',
                '..e..',
                '..e..']),
}
CELLIST_INK = dict(a=('vt_hair', 1.0), s=('vt_skin', 4.4), S=('vt_skin', 5.8), h=('vt_skin', 5.0), j=('vt_cloth_plum', 2.0), J=('vt_cloth_plum', 3.6),
                   t=('vt_denim', 1.4), T=('vt_denim', 2.8), o=('vt_steel', 0.8), w=('vt_burlington_wood', 2.4),
                   c=('vt_fox', 3.6), C=('vt_fox', 5.0), d=('vt_fox', 2.0), n=('vt_fox', 3.4), e=('vt_steel', 4.0))
# the bow: (column, row) of its frog, in the right hand, and of its tip, in the player's frame, at each place of a stroke (0 at the frog end, 2 at the tip end), across the cello's waist
BOW = {True: [((1, 10), (12, 7)), ((2, 10), (13, 7)), ((3, 10), (14, 7))],
       False: [((0, 7), (9, 5)), ((1, 7), (10, 5)), ((2, 7), (11, 5))]}
LEFT_HAND = {True: (9, 5), False: (7, 3)}          # on the neck, in the player's frame
STROKE = (0, 0, 1, 1, 2, 2, 2, 2, 2, 1, 1, 0, 0, 0, 0, 0)       # a slow down-bow and up-bow, twice a loop


def cellist(T, x0, foot, k, art=True):
    """The cellist with the bow at place k of its stroke: the player, the cello over them, the left hand on its neck, then the bow's stick as a pale 1 px line and the bowing hand at its
    frog."""
    rows = PLAYER[art]
    T.sprite(rows, x0, foot, CELLIST_INK)
    top = foot - len(rows) + 1
    off, cello = CELLO[art]
    T.sprite(cello, x0 + off, foot, CELLIST_INK)
    hx, hy = LEFT_HAND[art]
    T.dot(x0 + hx, top + hy, 'vt_skin', 5.0)
    (fx, fy), (tx, ty) = BOW[art][k]
    for x, y in pk.line(x0 + fx, top + fy, x0 + tx, top + ty):
        T.dot(x, y, 'vt_burlington_wood', 7.6)
    T.dot(x0 + fx, top + fy, 'vt_skin', 5.2)
    T.dot(x0 + fx, top + fy - 1, 'vt_cloth_plum', 3.0)


# ---- the plan of each version: measures in metres and shapes laid by hand (x, row). The face is the art's own world seen through a shorter lens with the horizon lower.

PLAN = {
    True: dict(
        cam=(92.0, 33), shore=(-2.8, 7.6, 34.0), mirror=0.8, darker=0.0,
        sky=[(0, 3.2), (6, 4.2), (11, 5.4), (15, 6.6), (20, 7.6), (26, 8.5), (33, 9.0)], glow=(14, 33, 26, 10, 0.8),
        ridges=[([(0, 20), (6, 17), (12, 19), (18, 22), (26, 23), (34, 20.5), (40, 18), (46, 19.5), (54, 22), (64, 21)], 4.2),
                ([(0, 25), (8, 24), (16, 26), (24, 27), (32, 25.5), (42, 26.5), (50, 25), (64, 26)], 3.0),
                ([(0, 30.5), (14, 30), (28, 30.8), (40, 30.3), (52, 30.8), (64, 30.5)], 1.6)],
        fleet=[('small', 15, 38), ('trim', 51, 40)],
        frames=(0.3, 7.4), lamps=((3.45, 0.3),), sway=0.35, hidden=3, arm_row=4,
        riders=[(0.16, 'left', (3.0, 0.8, 'vt_cloth_teal', 2.4)), (0.84, 'right', (8.0, 6.4, 'vt_cloth_red', 3.0))],
        cello=(3.0, 2.3),
    ),
    False: dict(
        cam=(65.0, 44), shore=(-2.8, 7.6, 34.0), mirror=0.8, darker=0.0,
        sky=[(0, 1.8), (10, 2.6), (25, 3.5), (30, 5.8), (36, 7.8), (44, 9.0)], glow=(14, 44, 24, 9, 0.8),
        ridges=[([(0, 35), (5, 33.5), (10, 34.5), (16, 36.5), (24, 37.5), (32, 36.5), (38, 35), (44, 35.8), (52, 37.2), (64, 36.8)], 4.2),
                ([(0, 39), (8, 38.5), (16, 39.8), (24, 40.2), (32, 39.4), (42, 39.8), (50, 39.2), (64, 39.8)], 3.0),
                ([(0, 42.4), (14, 42), (28, 42.6), (40, 42.2), (52, 42.6), (64, 42.4)], 1.6)],
        fleet=[('tiny', 20, 48), ('tiny', 2, 51)],
        frames=(0.3, 5.9), lamps=((3.45, 0.3),), sway=0.35, hidden=2, arm_row=3,
        riders=[(0.16, 'small_left', (3.0, 0.8, 'vt_cloth_teal', 2.4)), (0.84, 'small_right', (8.0, 6.4, 'vt_cloth_red', 3.0))],
        cello=(3.0, 2.3),
    ),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        cam = Camera(*P['cam'])
        shore = Shore(*P['shore'])
        sky(T, P['sky'], P['glow'])
        tops = ridges(T, P['ridges'], cam.H)
        on, water = deck(T, cam, shore)
        lake(T, P, tops, water)
        for s_, back in P['lamps']:
            lx, lz = shore.place(s_, back)
            cx, foot = cam.at(lx, 0.0, lz)
            pool(T, cx + 2, foot + 4, 16 * cam.f / 92, 6 * cam.f / 92, 3.0, on)
        T.cam, T.shore, T.water, T.deck = cam, shore, water, on
        _STILL[art] = T
    return _STILL[art]


def sway_at(p, P):
    """The swing's sway (metres toward the lake) at pose p: two gentle swings a loop."""
    return P['sway'] * np.sin(2 * np.pi * 2 * p / BEATS)


def scene(art, p=0):
    P = PLAN[art]
    T0 = still(art)
    T = T0.copy()
    cam, shore = T0.cam, T0.shore
    boats(T, P['fleet'], T0.water)
    for s0 in P['frames']:
        frame(T, cam, shore, s0)
        first = s0 == P['frames'][0]
        riders = seated(cam, shore, s0, P['riders'], P['hidden']) if first else ()
        swing(T, cam, shore, s0, sway_at(p, P) if first else 0.0, riders, P['arm_row'])
    for s, back in P['lamps']:
        lamp_post(T, cam, shore.place(s, back))
    x, z = shore.place(*P['cello'])
    cx, foot = cam.at(x, 0.0, z)
    cellist(T, int(round(cx)) - len(PLAYER[art][0]) // 2, int(round(foot)), STROKE[p % 16], art)
    # break any small plus a mast leaves on a bright line of the water, or the bow on the cello's edge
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'boardwalk')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_night', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'burlington dusk': [(y, pk.shade('vt_burlington_sky', s)) for y, s in PLAN[False]['sky'] if y <= 30]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
