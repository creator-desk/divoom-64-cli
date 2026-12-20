"""maple-dirt-road: Back Road, a dirt road through a tunnel of yellow maples beside a stone wall, a rusty mailbox, a fox crossing, leaves drifting down; Vermont, on a 64x64 LED panel.

The picture. A clear October afternoon in Vermont, the sun low on the left. We stand on a dirt back lane and look along it: its two edges run away from us and meet far off, where it bends a little
to the right and comes out of the trees into the light. Its two wheel ruts and the strip of grass between them follow the edges into the distance. Old sugar maples stand along both sides, their trunks
in two uneven rows, and their butter-yellow crowns arch over the lane from left and right and close above it into a tunnel of yellow, each crown lit along its top and its sunward side and shaded
underneath, with a few holes of blue sky. The low sun reaches in under the crowns from the left, so the lane lies in long bands of warm light and long blue shadow, the trunks' shadows reaching
across it. On the right a low dry-stone wall of irregular grey stones, grey-blue between them, follows the lane's edge into the distance, broken by an old gateway; in front of it, before the
gateway, stands a rusty mailbox on one weathered post, its flag down. Yellow leaves lie along the verges and on the woods' floor.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a red fox trots across the lane, in the light. It goes on to the left in clean steps and off the panel, and the lane lies
quiet while a few leaves drift down slowly; then the fox comes out of the gateway in the wall, from behind its near end, and trots out into the lane again.

The face. Eye level is twelve rows lower, so the tunnel's crowns fill the top behind the clock and the date, lit yellow there and in the series' dark text pair; the lane, the wall, the mailbox and the
fox lie below row 28, where they can move.

Scale (a person is 1.7 m). One pinhole camera per version, the eye a person's height over the lane, 1.0 m to the right of its middle. The lane is 4.2 m wide, the wall 0.8 m high and 0.55 m thick, 0.6 m
off the lane's right edge, the gateway 1.7 m wide; maples 0.45 to 0.6 m through, their crowns 4.5 to 9.5 m up. The mailbox's box is 0.58 m long and 0.32 m high on a post 1.0 m tall, 6 m away. The fox
is 0.4 m tall at the shoulder and 1 m long with its tail, crossing 8 m away: 11 px a metre in the art (13 px long, 6 rows with its ears) and 8.7 px on the face (10 px, 5 rows); the mailbox's box is 8 x 5
px in the art and 7 x 4 on the face.

Ramps (vt_*) and helpers are the opener's, from covered_bridge_brook.py; this design adds `vt_backroad_rust` (the mailbox). Its own helpers: `View` (the camera, the lane's middle as it bends, the
ground under each pixel and where a ray meets a surface along the lane), `lit` (the low sun's light and shadow at a place, from hand-laid bands of light and the trunks' shadows), `woods` (the
deep woods and the opening at the tunnel's end), `ground` (lane, ruts, grass strip, verges, leaf litter), `wall` (a dry-stone wall of irregular stones from a Voronoi of hand-jittered seeds, with
its top, its gateway and the far side's end), `trees` (trunks, limbs and crowns of overlapping billows, laid far to near with a depth test), `mailbox`, `fox` (FOX, two sizes and two trot poses),
`drift` (a few falling leaves in lanes)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'maple-dirt-road'
FRAMES, SPEED = 48, 200
META = {"title": "Back Road", "category": "nature",
        "description": "A dirt road runs through a tunnel of yellow maples in low October sun beside a dry-stone wall in Vermont, a rusty mailbox at the gateway, a fox trotting across and a few leaves drifting down. "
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
    # ---- this design's own
    # rusty mailbox: dark rust (0-2), red brown (3-5), rust orange in sun (6-8), pale (9-10)
    'vt_backroad_rust': pk.make_ramp(['#24121E', '#4E2224', '#7E3A28', '#AE5A30', '#D68C56', '#F2C8A0']),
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


def ramp_step(name, step):
    return colours(name, np.array(step, float))


# ---- the light: a clear low October sun on the left, a little ahead of us, 20 degrees up (the opener's)

SUN = np.array([-0.88, 0.32, 0.08])
SUN = SUN / np.linalg.norm(SUN)
SLANT = -SUN[2] / SUN[0]              # a shadow cast across the lane moves this far toward us for each metre it runs to the right
EYE = 1.7

# the lane, in metres from its middle: half its width, the ruts, the grass strip; the wall's road face and back, its height, the gateway in it (from and to, along the lane)
HALF, RUT, CROWN = 2.1, 0.85, 0.22
WALL_IN, WALL_OUT, WALL_H = 2.7, 3.25, 0.5        # WALL_H: the top of its core; the top stones stand 0.1 to 0.25 m over it
GATE = (7.2, 8.9)
BEND = (24.0, 0.0024, 75.0)           # the lane bends right from 24 m on, curving this much, and runs straight on beyond 75 m
POST = dict(z=6.0, x=2.58, h=0.9)     # the mailbox's post: along, across from the lane's middle, height
BOX = dict(back=0.12, front=-0.42, low=0.9, high=1.24, half=0.12)     # a large rural box, 0.54 m long and 0.34 m tall
FOX_Z = 8.05


class View:
    """A pinhole camera: f px a metre at 1 m, the horizon on row H, the eye EYE over the lane; c: the lane's middle, in metres to our right (negative: to our left)."""

    def __init__(self, P):
        self.f, self.H, self.c = P['f'], P['H'], P['c']
        self.cx = 31.5
        with np.errstate(divide='ignore', invalid='ignore'):
            self.z = np.where(YY > self.H, self.f * EYE / (YY - self.H), np.inf)       # the ground under each pixel
        self.x = (XX - self.cx) * np.where(np.isfinite(self.z), self.z, 0) / self.f

    def mid(self, z):
        """The lane's middle at a distance z."""
        z0, k, z1 = BEND
        z = np.asarray(z, float)
        s = np.clip(z - z0, 0, z1 - z0)
        return self.c + k * s * s + 2 * k * (z1 - z0) * np.clip(z - z1, 0, None)

    def col(self, x, z):
        return self.cx + self.f * np.asarray(x, float) / z

    def row(self, h, z):
        return self.H + self.f * (EYE - np.asarray(h, float)) / z

    def along(self, off):
        """Where each column's ray meets the upright surface `off` m right of the lane's middle (it follows the bend): the distance per column, inf where it never does."""
        z0, k, z1 = BEND
        a = (np.arange(N) - self.cx) / self.f
        q = self.c + off
        with np.errstate(divide='ignore', invalid='ignore'):
            z_a = np.where(a * q > 0, q / a, np.inf)
            z_a = np.where(z_a <= z0, z_a, np.inf)
            disc = a * a - 4 * k * (q - a * z0)
            r = np.sqrt(np.maximum(disc, 0))
            s1, s2 = (a - r) / (2 * k), (a + r) / (2 * k)
            s = np.where(s1 >= 0, s1, np.where(s2 >= 0, s2, np.inf))
            z_b = np.where((disc >= 0) & (s <= z1 - z0), z0 + s, np.inf)
        return np.where(np.isfinite(z_a), z_a, z_b)


# ---- light and shade on the lane: hand-laid bands where the low sun comes in under the crowns, cut by the shadows of the trunks on the left


def lit(V, P, x, z, h=0.0):
    """1 in the sun, 0 in shade, at a place (x across, z along, h up). Shadows run across the lane toward the right and a little toward us; a band's edge is ragged where far crowns break it."""
    zs = np.asarray(z, float) + SLANT * np.asarray(x, float)
    xa = np.asarray(x, float)
    r1 = 1.0 * (vn(xa * 0.8 + 3 * h, zs * 0.35, 1.0, 61) - 0.5) * np.clip(zs / 10, 0.4, 1.5)
    r2 = 1.0 * (vn(xa * 0.8 + 3 * h, zs * 0.35, 1.0, 64) - 0.5) * np.clip(zs / 10, 0.4, 1.5)
    on = np.zeros(np.broadcast(zs, r1).shape, bool)
    for a, b in P['light']:
        on |= (zs + r1 >= a) & (zs + r2 <= b)
    for xt, zt, rt, top in P['trunks_left']:
        zt_s = zt + SLANT * xt
        rise = (np.asarray(x, float) - xt) * SUN[1] / -SUN[0] + h          # the sun ray's height where it passes the trunk
        on &= ~((np.abs(zs - zt_s) < rt * 1.3) & (np.asarray(x, float) > xt) & (rise < top))
    return on.astype(float)


# ---- the deep woods behind the trunks, the sky in the crowns' holes and the light at the tunnel's end


def woods(T, V, P):
    """The sky (vt_day by row), a pale warm glow and a far blue hill where the lane comes out of the trees, and round that opening the deep woods: far yellow maples in haze over a darker
    understorey. The opening is an arch over the lane's far end."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, 'vt_day', whole(np.clip(s, 0, 10), 4))
    vx = float(V.col(V.mid(70.0), 70.0))
    ox, oy, ow, oh = P['opening']
    glow = np.exp(-((XX - vx) / 7.0) ** 2 - ((YY - V.H) / 5.0) ** 2)
    T.step = np.where(T.isa('vt_day'), whole(np.clip(T.step - 0.6 + 0.8 * glow, 0, 8.4), 4), T.step)
    far = (YY >= V.H - 2 - np.round(1.2 * vn(XX / 2.0, 0 * XX, 1.0, 5))) & (YY <= V.H)
    T.put(far, 'vt_birch_gold', whole(6.4 - 0.6 * (YY - V.H + 2) + 0.8 * (vn(XX, YY, 1.0, 6) - 0.5), 2))
    T.put(YY == V.H, 'vt_pasture', 6.6)
    d = np.hypot((XX - vx - ox) / ow, np.maximum(YY - oy, 0) / oh + np.minimum(YY - oy, 0) / (0.8 * oh))
    deep = (d > 1.0 + 0.12 * (vn(XX, YY, 2.5, 7) - 0.5)) & (YY <= V.H) & (YY >= P['deep_top'])
    k = np.clip((YY - P['deep_top']) / max(1.0, V.H - P['deep_top']), 0, 1)
    tone = 3.6 + 1.0 * (vn(XX / 1.6, YY / 1.3, 1.0, 9) - 0.5) - 1.2 * k + 0.6 * (vn(XX / 4, YY / 3, 1.0, 10) > 0.62)
    T.put(deep, 'vt_butter', whole(tone, 2))
    under = deep & (YY > V.H - P['understorey'] + 1.2 * (vn(XX / 2, 0 * XX, 1.0, 12) - 0.5))
    T.put(under, 'vt_butter', whole(2.2 + 0.8 * (vn(XX, YY, 1.5, 13) - 0.5), 2))
    T.depth[deep] = 90.0


# ---- the ground: lane, ruts, grass strip, verges, the woods' floor of fallen leaves


def ground(T, V, P):
    """Every pixel below the horizon, by where it lies across the lane. In the sun the lane is tan dust and in shade blue violet; ruts a step darker and smoother; the strip between them
    grass, thinning far off; the verges grass under fallen leaves; the woods' floor yellow and orange leaves. Far off everything melts into the light at the tunnel's end."""
    g = np.isfinite(V.z) & (V.z < 400)
    z, x = np.where(g, V.z, 1e3), np.where(g, V.x, 0)
    u = x - V.mid(z)
    sun = lit(V, P, x, z)
    T.sun = sun
    near = np.clip(1 - (z - 4) / 30, 0, 1)                 # detail fades with distance
    edge = HALF + 0.12 * (vn(z * 1.3, 0 * z, 1.0, 21) - 0.5) * 2
    lane = g & (np.abs(u) <= edge)
    rut = lane & (np.abs(np.abs(u) - RUT) < 0.2 + 0.05 * np.sin(z * 1.7))
    strip = lane & (np.abs(u - 0.05 * np.sin(z * 0.7)) < CROWN * (0.6 + 0.5 * vn(z * 0.8, 0 * z, 1.0, 23))) & (z < 26)
    dirt = np.where(sun > 0.5, 6.1, 2.8) + 0.5 * (vn(u * 3, z * 1.2, 1.0, 24) - 0.5) * near - np.where(sun > 0.5, 1.4, 1.0) * rut
    T.put(lane, 'vt_dirt', whole(dirt, 2))
    T.put(strip, 'vt_pasture', whole(np.where(sun > 0.5, 4.2, 2.8) + 0.8 * (vn(u * 9, z * 3, 1.0, 25) - 0.5), 2))
    fallen = strip & (_hash(np.floor(u * 9), np.floor(z * 3), 19) > 0.86)
    T.put(fallen, 'vt_butter', whole(np.where(sun > 0.5, 5.4, 2.8), 2))
    verge = g & ~lane & (np.abs(u) < HALF + 0.9)
    T.put(verge, 'vt_pasture', whole(np.where(sun > 0.5, 5.4, 2.0) + 0.8 * (vn(u * 4, z * 2, 1.0, 26) - 0.5), 2))
    floor = g & ~lane & ~verge
    leafy = vn(u * 2.2 * np.clip(near * 1.5, 0.25, 1), z * 1.6 * np.clip(near * 1.5, 0.25, 1), 1.0, 27)
    kind = np.where((leafy > 0.66) & (z < 25), 1, 0)
    # in the woods the sun comes through in round patches, not the lane's bands (level bands there read as rails); far off the floor is one soft litter
    patch = (vn(u * 1.1, z * 0.7, 1.0, 31) > 0.64) & (z < 16)
    floor_sun = np.where(floor, patch, sun > 0.5)
    for k_, (ramp, sunny, shady) in enumerate((('vt_butter', 4.8, 2.8), ('vt_orange', 4.4, 2.6))):
        on = (floor | (verge & (vn(u * 5, z * 3, 1.0, 28) > 0.58) & (z < 20))) & (kind == k_)
        soft = np.where(floor_sun, sunny, shady) * near + (1 - near) * 3.4
        T.put(on, ramp, whole(soft + 0.9 * near * (vn(u * 5, z * 4, 1.0, 29 + k_) - 0.5), 2))
    T.depth = np.where(g, z, T.depth)
    T.lane = lane
    return lane


# ---- the stone wall: dry-laid fieldstone, each stone its own rounded lump, dark gaps between them, moss on some tops, and a lumpy top edge

STONE_INK = (('vt_granite', -0.2), ('vt_weathered', 0.3), ('vt_slate', 0.3), ('vt_bark', 0.7), ('vt_weathered', -0.1), ('vt_cow', 0.0))    # ramp and a lift to its step: blue greys, warm greys and browns


def wall_stones():
    """Every stone of the wall as (z, u, h, half length, half height, half depth, colour, mossy, id): five courses along each length of wall, three on the road side and two
    behind, each stone 0.3 to 0.62 m long, the top ones higher or lower stone by stone, so the top edge is lumpy."""
    out = []
    courses = ((2.84, 0.1, 0.11, 0), (2.84, 0.31, 0.11, 1), (2.86, 0.5, 0.12, 2), (3.1, 0.3, 0.12, 3), (3.08, 0.52, 0.13, 4))
    for z0, z1 in ((3.0, GATE[0]), (GATE[1], 70.0)):
        for u, h, b, c in courses:
            z = z0 + 0.2 * float(_hash(c, z0, 81))
            i = 0
            while z < z1 - 0.15:
                q = [float(_hash(i, c * 7 + z0, k)) for k in (82, 83, 84, 85, 86, 87)]
                L = 0.3 + 0.32 * q[0]
                half = min(L / 2, (z1 - z) / 2 + 0.04)
                hb = b * (0.8 + 0.5 * q[1])
                hc = h + (0.07 * (q[2] - 0.5) * 2 if c in (2, 4) else 0.03 * (q[2] - 0.5))
                out.append((z + half, u + 0.05 * (q[3] - 0.5), hc, half + 0.03, hb, 0.15, int(q[4] * len(STONE_INK)), c in (2, 4) and q[5] > 0.62, c * 1000 + i))
                z += 2 * half + 0.005
                i += 1
    return out


def wall(T, V, P):
    """The wall: first its core (its road face and top as two planes, in deep shade), which shows as the gaps between stones; then each stone, a rounded lump found where each pixel's ray
    meets it, lit by the low sun from the left where a light band reaches it and by the sky from above, its own grey or brown, moss on some top stones. Far off the stones shrink below a pixel
    and the gaps grow paler, so the wall melts into texture."""
    zc = V.along(WALL_IN + 0.08)
    z = np.broadcast_to(zc[None, :], (N, N))
    with np.errstate(invalid='ignore'):
        h = EYE - (YY - V.H) * z / V.f
    gate = (z > GATE[0] - 0.3) & (z < GATE[1] + 0.4)          # the core stops short of the gateway, so each end is stones only
    face = np.isfinite(z) & (h >= 0) & (h <= WALL_H) & ~gate & (z < T.depth) & (z > 3.0)
    gap = np.clip(1.0 + 1.8 * np.clip((z - 8) / 30, 0, 1), 1, 2.8)
    T.put(face, 'vt_cellar', whole(gap, 2))
    T.depth = np.where(face, z, T.depth)
    with np.errstate(divide='ignore', invalid='ignore'):
        zt = np.where(YY > V.H, V.f * (EYE - WALL_H) / (YY - V.H), np.inf)
    ut = (XX - V.cx) * np.where(np.isfinite(zt), zt, 0) / V.f - V.mid(zt)
    top = np.isfinite(zt) & (ut >= WALL_IN + 0.08) & (ut <= WALL_OUT - 0.05) & ~((zt > GATE[0] - 0.3) & (zt < GATE[1] + 0.4)) & (zt < T.depth) & (zt > 3.0)
    T.put(top, 'vt_cellar', whole(np.clip(1.4 + 1.8 * np.clip((zt - 8) / 30, 0, 1), 1, 3.0), 2))
    T.depth = np.where(top, zt, T.depth)
    dx = (XX - V.cx) / V.f
    dy = (YY - V.H) / V.f
    for zs, u, hs, a, b, c, ink, mossy, sid in wall_stones():
        xs = float(V.mid(zs)) + u
        col, row = float(V.col(xs, zs)), float(V.row(hs, zs))
        rx = V.f * (c + abs(xs) * a / zs) / zs + 1.5
        ry = V.f * (b + (EYE - hs) * a / zs) / zs + 1.5
        x0, x1 = max(0, int(col - rx)), min(N, int(col + rx) + 2)
        y0, y1 = max(0, int(row - ry)), min(N, int(row + ry) + 2)
        if x0 >= x1 or y0 >= y1:
            continue
        ddx, ddy = dx[y0:y1, x0:x1], dy[y0:y1, x0:x1]
        A = ddx ** 2 / c ** 2 + ddy ** 2 / b ** 2 + 1 / a ** 2
        B = -2 * ddx * xs / c ** 2 - 2 * ddy * (EYE - hs) / b ** 2 - 2 * zs / a ** 2
        C = xs ** 2 / c ** 2 + (EYE - hs) ** 2 / b ** 2 + zs ** 2 / a ** 2 - 1
        disc = B * B - 4 * A * C
        t = (-B - np.sqrt(np.maximum(disc, 0))) / (2 * A)
        here = (disc > 0) & (t < T.depth[y0:y1, x0:x1])
        if not here.any():
            continue
        nx, nh, nz = (t * ddx - xs) / c ** 2, (EYE - t * ddy - hs) / b ** 2, (t - zs) / a ** 2
        nn = np.sqrt(nx * nx + nh * nh + nz * nz) + 1e-9
        nx, nh, nz = nx / nn, nh / nn, nz / nn
        sun = float(lit(V, P, xs - c, zs, hs)) > 0.5
        face_sun = np.clip(SUN[0] * nx + SUN[1] * nh + SUN[2] * nz, 0, 1)
        ramp, lift = STONE_INK[ink]
        near = float(np.clip(1 - (zs - 6) / 30, 0.3, 1))
        tone = 3.5 + lift + 0.8 * (float(_hash(sid, zs, 88)) - 0.5) + 0.7 * np.clip(nh, 0, 1) * near + (1.5 * face_sun if sun else 0.3 * face_sun) * near
        tone = tone - 0.9 * (nh < -0.45) * near                       # its underside, in its own shadow
        tone = (1 - near) * 3.6 + near * tone if zs > 30 else tone
        T.step[y0:y1, x0:x1] = np.where(here, whole(np.clip(tone, 1.2, 7.4), 2), T.step[y0:y1, x0:x1])
        T.name[y0:y1, x0:x1] = np.where(here, T.index(ramp), T.name[y0:y1, x0:x1])
        if mossy and zs < 30:
            moss = here & (nh > 0.55) & (_hash(np.floor(t * ddx * 12), np.floor(t * 12), sid) > 0.35)
            T.step[y0:y1, x0:x1] = np.where(moss, 3.2 + 1.0 * sun, T.step[y0:y1, x0:x1])
            T.name[y0:y1, x0:x1] = np.where(moss, T.index('vt_pine'), T.name[y0:y1, x0:x1])
        T.depth[y0:y1, x0:x1] = np.where(here, t, T.depth[y0:y1, x0:x1])


# ---- the maples: trunks, limbs and crowns of overlapping billows, laid far to near

CROWN_RAMPS = ('vt_butter', 'vt_orange', 'vt_scarlet')
# crown tones from lit to shade on each ramp, so neighbours stay close in value: highlight, lit, body, shade
CROWN_TONE = {'vt_butter': (7.0, 6.0, 5.0, 3.8), 'vt_orange': (6.6, 5.6, 4.6, 3.6), 'vt_scarlet': (6.4, 5.4, 4.4, 3.4)}


def billows(P, V):
    """Every crown's billows as (z, x, h, radius, ramp, tree, k), from the hand-laid trunks: each crown is a broad dome of 12 to 20 billows over its trunk's fork, leaning in over the lane, so
    the two rows meet overhead; one billow always closes over the fork."""
    out = []
    for side, key in ((-1, 'trunks_left'), (1, 'trunks_right')):
        for i, (xt, zt, rt, top) in enumerate(P[key]):
            tree = (side, i)
            ramp = P['kinds'].get(f'{"L" if side < 0 else "R"}{i}', 'vt_butter')
            n = 16 if zt < 30 else 9
            out.append((zt, xt - side * 0.3, top + 0.9, 1.0, ramp, tree, 0, zt))
            for j in range(1, n):
                a, b, c = (float(_hash(i + 3 * side, j, q)) for q in (51, 52, 53))
                hb = top + 0.6 + 5.2 * a ** 0.8
                reach = 0.4 + P['reach'] * b * np.clip((hb - top) / 4.5, 0.25, 1.1)          # higher billows lean farther in
                bx = xt - side * reach + 0.8 * (c - 0.5)
                bz = zt + 3.6 * (float(_hash(i + 3 * side, j, 55)) - 0.5)
                R = (0.75 + 0.55 * float(_hash(i + 3 * side, j, 54))) * float(np.clip(zt / 13.0, 0.85, 1.35))
                seam = P['seam'] * (0.6 + 0.8 * float(_hash(i + 3 * side, j, 56))) + 0.2 * R      # each side's crowns reach to about the middle, where the two rows meet
                bx = side * max(side * bx, seam)
                out.append((bz, bx, hb, R, ramp, tree, j, zt))
    for x, z, h, R, ramp in P['extra']:
        out.append((z, x, h, R, ramp, (0, 0), 0, z))
    # crowns far to near; within a crown from its top down, so each lower clump lies over the one above and shows its lit upper side
    return sorted(out, key=lambda b: (-b[7], b[5], -b[2], b[1]))


def trees(T, V, P):
    """Trunks (leaning a little, each its own way, tapering, lit on the left toward the sun, with furrows), each closing into its crown, then all billows far to near with a depth
    test. Each billow is a knobbed dome lit at its upper left; its tone also falls with its place in its own crown, so a crown has a lit top and a shaded underside while neighbouring billows stay
    close in value."""
    for side, key in ((-1, 'deep_left'), (1, 'deep_right'), (-1, 'trunks_left'), (1, 'trunks_right')):
        far = key.startswith('deep')
        for i, (xt, zt, rt, top) in enumerate(P[key]):
            lean = 0.05 * (float(_hash(i, side, 61)) - 0.5) * 2 - side * 0.03
            hh = EYE - (YY - V.H) * zt / V.f                       # the height each row looks at, at the trunk's distance
            hh_c = np.clip(hh, 0, None)
            x = V.mid(zt) + xt + lean * hh_c
            r = rt * (1 - 0.22 * np.clip(hh_c / max(top, 1e-3), 0, 1.2))
            c0, c1 = V.col(x - r, zt), V.col(x + r, zt)
            on = (XX + 0.5 > c0) & (XX - 0.5 < c1) & (hh >= 0) & (hh <= top + (0.6 if far else 0.0)) & (zt < T.depth)
            if far:                                                # a far trunk melts up into the leaves of the deep woods, never a cut top
                on &= vn(XX * 3.0, YY * 1.5, 1.0, 66 + i) > np.clip((hh - top + 2.2) / 2.2, 0, 1)
            k = (XX - c0) / np.maximum(1e-3, c1 - c0)
            sunny = lit(V, P, x - r, zt - 0.2, np.clip(hh, 0, 3)) > 0.5
            furrow = 0.5 * (vn(XX * 2.0 + 7 * i, YY / 3.0, 1.0, 62 + i) > 0.6)
            tone = np.where(k < 0.38, np.where(sunny, 6.6, 5.0), np.where(k < 0.72, 4.4, 3.4)) - furrow
            if far:
                tone = np.where(k < 0.5, 3.6, 2.8) + 0 * tone
            T.put(on, 'vt_bark', whole(tone, 2))
            T.depth = np.where(on, np.where(hh > top - 1.2, zt + 2.5, zt), T.depth)      # its top lies behind its own crown, which closes over it
    B = billows(P, V)
    crowns = {}
    for bz, bx, hb, R, ramp, tree, j, zt in B:                       # each crown's middle and reach on the panel, from its billows
        x = V.mid(bz) + bx
        sx, sy, r = float(V.col(x, bz)), float(V.row(hb, bz)), V.f * R / bz
        crowns.setdefault(tree, []).append((sx - r, sx + r, sy - r, sy + r))
    shape = {}
    for tree, boxes in crowns.items():
        a = np.array(boxes)
        shape[tree] = ((a[:, 0].min() + a[:, 1].max()) / 2, (a[:, 2].min() + a[:, 3].max()) / 2,
                       max(2.0, (a[:, 1].max() - a[:, 0].min()) / 2), max(2.0, (a[:, 3].max() - a[:, 2].min()) / 2))
    for rank, (bz, bx, hb, R, ramp, tree, j, zt) in enumerate(B):
        x = V.mid(bz) + bx
        sx, sy = float(V.col(x, bz)), float(V.row(hb, bz))
        r = V.f * R / bz
        u, v = (XX - sx) / (r * 1.12), (YY - sy) / r
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.11 * np.sin(5 * turn + 1.3 * j + bz) - 0.07 * np.sin(9 * turn + j)
        deep = zt - 0.6 - 1e-4 * rank
        here = (d < 1) & (deep < T.depth)
        hi, li, body, sh = CROWN_TONE[ramp]
        # the low sun from the left lights each billow's left and upper side; the crowns on the right, across the lane from the sun, face it and glow, those on the left show us
        # their shaded side; and each crown is darker toward its underside
        cx_, cy_, rx, ry = shape[tree]
        W = (sy - cy_) / ry
        uu, vv = np.clip(u, -1, 1), np.clip(v, -1, 1)
        nz = np.sqrt(np.clip(1 - uu * uu - vv * vv, 0, 1))
        sun = np.clip(SUN[0] * uu - SUN[1] * vv - SUN[2] * nz, -1, 1)       # each pixel's face of the billow turned toward the sun or away
        side = tree[0]
        base = body + (0.4 if side > 0 else -0.2 if side < 0 else 0.0) - 1.1 * np.clip((W + 0.3) / 1.1, 0, 1)
        tone = base + np.where(sun > 0.15, 1.0 + 0.8 * (sun > 0.6), np.where(sun > -0.35, 0.0, -1.0))
        tone = np.where((d > 0.8) & (v > 0.3), tone - 0.5, tone)           # a darker lower edge sets each clump off the one behind
        tone = tone + 0.25 * (float(_hash(bz, bx, 57)) - 0.5)
        T.put(here, ramp, whole(np.clip(tone, sh - 0.6, hi + 0.4), 2))
        T.depth = np.where(here, deep, T.depth)


# ---- the mailbox: a rural box, a loaf with a round top, on one short weathered post, its door end toward the lane, its flag down along its side and plain


def mailbox(T, V, P):
    """The box's long side faces us. Its top is a half round: the top row is short of both ends by a pixel, the second row a little short at the back; lit along its top, the side below
    in shade, a darker bottom row and rust patches. The door end toward the lane is a lit column with a dark seam behind it. The post, a short weathered square, stands under the back
    half, so post and box never make a T. The flag lies down along the side at the back, on the middle row, plain."""
    z, x = POST['z'], V.mid(POST['z']) + POST['x']
    c0, c1 = float(V.col(x - 0.05, z)), float(V.col(x + 0.05, z))
    r0, r1 = float(V.row(POST['h'], z)), float(V.row(0.0, z))
    post = (XX + 0.5 > c0) & (XX - 0.5 < c1 + 0.4) & (YY >= np.round(r0)) & (YY <= r1)
    k = (XX - c0) / max(1e-3, c1 - c0 + 0.4)
    T.put(post, 'vt_weathered', whole(np.where(k < 0.5, 5.0, 2.8) - 0.4 * (YY > r1 - 2), 2))
    T.depth = np.where(post, z, T.depth)
    zb = z - BOX['half']
    a0, a1 = int(round(float(V.col(x + BOX['front'], zb)))), int(round(float(V.col(x + BOX['back'], zb))))
    y0, y1 = int(round(float(V.row(BOX['high'], zb)))), int(round(float(V.row(BOX['low'], zb)))) - 1
    # the litter behind it in the woods stays yellow, so the rust box never melts into orange leaves
    around = (XX >= a0 - 2) & (XX <= a1 + 2) & (YY >= y0 - 2) & (YY <= y1 + 2) & T.isa('vt_orange') & (T.depth > zb)
    T.put(around, 'vt_butter', T.step)
    # seen three-quarter from the lane: the door end is an arch two pixels wide (its top corners rounded off), lit by the sun; behind it a dark seam, then the long side, its round
    # roof a lit top row that curves down at the back
    for yy in range(y0, y1 + 1):
        j = yy - y0
        for xx in range(a0, a1 + 1):
            if not (0 <= xx < N and 0 <= yy < N):
                continue
            i = xx - a0
            if j == 0 and (i == 0 or xx == a1):                    # the round of the arch, and of the roof at the back
                continue
            if i <= 1:
                tone = (7.0 if j <= 1 else 6.0) - 0.6 * (i == 1) * (j > 1)        # the door
            elif i == 2:
                tone = 2.6 if j > 0 else 4.6                       # the seam where the door shuts
            else:
                tone = 6.8 if j == 0 else 5.0 if j == 1 else 3.0 if yy == y1 else 3.8
                tone += -0.6 * (_hash(xx, yy, 71) > 0.72) * (j > 1)     # rust patches
            T.dot(xx, yy, 'vt_backroad_rust', tone)
            T.depth[yy, xx] = zb
    fy = y0 + (y1 - y0 + 1) // 2
    for xx in range(a1 - P['flag'], a1):
        if 0 <= xx < N and 0 <= fy < N:
            T.dot(xx, fy, 'vt_barn_red', 4.8)
    return post


# ---- the fox, facing left, feet on the last row: o coat, l its lit back, a shaded brush, w white tip, cheek and chest, e eye, n nose, k black legs and ear tips
FOX = {
    True: [['..k.k.........',
            '..oooo........',
            '.ooeoollllll..',
            'nwwooooooooaa.',
            '...wwoooooo.aa',
            '...kk...kk...w',
            '..k..k.k..k...'],
           ['..k.k.........',
            '..oooo........',
            '.ooeoollllll..',
            'nwwooooooooaa.',
            '...wwoooooo.aa',
            '....kk..kk...w',
            '....k.k..k.k..']],
    False: [['..k.k......',
             '.ooeoo.....',
             'nwoollllla.',
             '..wwooooooa',
             '...k....k.w',
             '..k.k..k.k.'],
            ['..k.k......',
             '.ooeoo.....',
             'nwoollllla.',
             '..wwooooooa',
             '...kk..kk.w',
             '...k.k..k.k']],
}
FOX_INK = dict(o=('vt_fox', 5.6), l=('vt_fox', 7.0), a=('vt_fox', 3.8), w=('vt_fox', 9.6), e=('vt_bark', 0.4), n=('vt_bark', 0.4), k=('vt_bark', 0.6))


def fox_at(p, P):
    """The fox's left column at pose p, or None while it is away: at pose 0 it is in the middle of the lane; it trots left 3 px a pose and is gone by pose 13; from pose 23 it comes out of the
    gateway, from behind the wall's near end, and trots in to its place."""
    x0, step, back = P['fox']
    q = p if p < 16 else p - BEATS
    x = x0 - step * q
    if q >= 0 and x < -len(FOX[True][0][0]):
        return None
    if q < 0 and q < -back:
        return None
    return x


def fox(T, V, P, p, art):
    """The fox in the lane at pose p, drawn with the depth test, so the wall's near end hides it as it comes through the gateway."""
    x = fox_at(p, P)
    if x is None:
        return
    rows = FOX[art][(p // 1) % 2]
    foot = int(round(float(V.row(0.0, FOX_Z)))) - 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            xx, yy = x + i, foot - len(rows) + 1 + j
            if 0 <= xx < N and 0 <= yy < N and FOX_Z < T.depth[yy, xx]:
                ramp, st = FOX_INK[ch]
                T.dot(xx, yy, ramp, st)


# ---- falling leaves: (column, first row, colour, phase); each drops a pixel every second pose for 16 rows, rocking a pixel side to side as it turns, out of a crown's underside and down
# onto the leaves on the ground; three pixels, lit, mid and dark, in two shapes by turns
LEAF_INK = (('vt_butter', 7.6, 5.6, 4.2), ('vt_orange', 7.0, 5.4, 3.8), ('vt_butter', 7.2, 5.2, 4.0))
LEAF_SHAPES = (((0, 0, 1), (1, 0, 2), (1, 1, 3)), ((0, 0, 2), (1, 0, 1), (0, 1, 3)))


def drift(T, P, p):
    for x0, y0, kind, ph in P['leaves']:
        s = (ph + p // 2) % 16
        x = x0 + (1 if (s // 4) % 2 else 0) + s // 6
        y = y0 + s
        ramp = LEAF_INK[kind][0]
        for dx, dy, k in LEAF_SHAPES[(s // 3) % 2]:
            if 0 <= x + dx < N and 0 <= y + dy < N:
                T.dot(x + dx, y + dy, ramp, LEAF_INK[kind][k])


# ---- the plan of each version: measures and shapes laid by hand

PLAN = {
    True: dict(
        f=88.0, H=28, c=-1.0,
        sky=[(0, 4.2), (10, 5.4), (20, 7.2), (28, 8.6)],
        opening=(0.5, 22.0, 7.5, 7.0), deep_top=12, understorey=4,
        light=[(5.6, 7.0), (7.55, 9.9), (11.4, 13.2), (15.2, 18.0), (21.5, 25.0), (29.5, 34.5), (41.0, 49.0), (57.0, 72.0)],
        trunks_left=[(-3.05, 9.6, 0.27, 3.0), (-3.9, 13.2, 0.2, 3.4), (-3.1, 17.0, 0.3, 3.2), (-4.4, 21.5, 0.18, 3.6), (-3.3, 24.6, 0.25, 3.3), (-3.8, 31.0, 0.3, 3.6),
                     (-3.2, 37.5, 0.2, 3.9), (-4.2, 44.0, 0.28, 4.6), (-3.3, 52.0, 0.24, 5.0), (-3.6, 61.0, 0.3, 5.4)],
        trunks_right=[(5.9, 11.0, 0.3, 3.2), (5.3, 19.5, 0.22, 3.5), (3.8, 22.0, 0.27, 3.3), (4.1, 27.0, 0.22, 3.6), (3.75, 31.0, 0.3, 3.4), (4.6, 36.0, 0.2, 3.8),
                      (3.8, 40.5, 0.27, 4.0), (4.2, 48.0, 0.22, 4.6), (3.7, 56.0, 0.28, 5.0), (4.0, 65.0, 0.3, 5.4)],
        deep_left=[(-7.5, 16.0, 0.16, 3.4), (-6.8, 34.0, 0.16, 3.6)],
        deep_right=[(7.8, 25.0, 0.16, 3.4), (6.6, 44.0, 0.16, 3.6)],
                kinds={},
        extra=[],
        flag=2, reach=2.4, seam=0.0, holes=[(22, 3, 3.2, 2.2), (44, 9, 2.4, 1.8), (9, 12, 2.0, 1.6)],
        fox=(24, 3, 9),
        leaves=[(12, 20, 0, 0), (46, 19, 2, 9), (23, 18, 1, 5)]),
    False: dict(
        f=70.0, H=40, c=-1.0,
        sky=[(0, 4.8), (4, 5.2), (26, 6.6), (40, 8.4)],
        opening=(0.5, 34.0, 6.5, 7.0), deep_top=24, understorey=4,
        light=[(5.6, 7.0), (7.55, 9.9), (11.4, 13.2), (15.2, 18.0), (21.5, 25.0), (29.5, 34.5), (41.0, 49.0), (57.0, 72.0)],
        trunks_left=[(-3.05, 9.6, 0.27, 3.0), (-3.9, 13.2, 0.2, 3.4), (-3.1, 17.0, 0.3, 3.2), (-4.4, 21.5, 0.18, 3.6), (-3.3, 24.6, 0.25, 3.3), (-3.8, 31.0, 0.3, 3.6),
                     (-3.2, 37.5, 0.2, 3.9), (-4.2, 44.0, 0.28, 4.6), (-3.3, 52.0, 0.24, 5.0), (-3.6, 61.0, 0.3, 5.4)],
        trunks_right=[(5.9, 11.0, 0.3, 3.2), (5.3, 19.5, 0.22, 3.5), (3.8, 22.0, 0.27, 3.3), (4.1, 27.0, 0.22, 3.6), (3.75, 31.0, 0.3, 3.4), (4.6, 36.0, 0.2, 3.8),
                      (3.8, 40.5, 0.27, 4.0), (4.2, 48.0, 0.22, 4.6), (3.7, 56.0, 0.28, 5.0), (4.0, 65.0, 0.3, 5.4)],
        deep_left=[(-7.5, 16.0, 0.16, 3.4), (-6.8, 34.0, 0.16, 3.6)],
        deep_right=[(7.8, 25.0, 0.16, 3.4), (6.6, 44.0, 0.16, 3.6)],
                kinds={},
        extra=[],
        flag=1, reach=2.4, seam=0.0, holes=[(25, 2, 3.0, 2.0), (6, 22, 2.0, 1.8)],
        fox=(22, 3, 9),
        leaves=[(3, 29, 0, 0), (57, 30, 2, 9), (36, 28, 1, 5)]),
}

# the lowest step of each ramp safe behind the dark text pair (from the opener's table), and the box the clock and date can light on the face, with a margin
DARK_FROM = {'vt_day': 4.6, 'vt_butter': 3.8, 'vt_orange': 5.3, 'vt_scarlet': 7.6, 'vt_haze': 5.5}
TEXT_BOX = (17, 4, 45, 24)

_STILL = {}


def text_ground(T):
    """Behind the clock and the date on the face: each crown pixel there held within half a step of the mean round it (7 x 7), so the crowns keep their broad light and shade but no lone
    darker leaf pixel sits beside a stroke of a digit (it makes a plus with the stroke), and none below its ramp's safe step for the dark text pair; the change fades out over four pixels
    round the box. Anything else there (bark) becomes a lit crown, and the sky is kept to its own safe step."""
    x0, y0, x1, y1 = TEXT_BOX
    gap = np.maximum(np.maximum(x0 - XX, XX - x1), np.maximum(y0 - YY, YY - y1))
    w = np.clip(1 - gap / 5.0, 0, 1)
    box = gap <= 0
    other = box & ~T.isa(*[n for n in DARK_FROM if n in T.names])
    T.put(other, 'vt_butter', 5.6)
    leaf = T.isa('vt_butter') & (w > 0)
    pad = np.pad(np.where(T.isa('vt_butter'), T.step, 5.6), 3, mode='edge')
    mean = sum(pad[dy:dy + N, dx:dx + N] for dy in range(7) for dx in range(7)) / 49.0
    calm = np.maximum(np.clip(T.step, mean - 0.5, mean + 0.5), DARK_FROM['vt_butter'] + 0.6)
    T.step = np.where(leaf, whole(T.step * (1 - w) + calm * w, 2), T.step)
    for _ in range(8):                                         # and no pixel more than half a step darker than any neighbour, so the strokes never meet a dark notch
        pad = np.pad(np.where(T.isa('vt_butter'), T.step, 0), 1, mode='edge')
        most = np.max(np.stack([pad[dy:dy + N, dx:dx + N] for dy in range(3) for dx in range(3)]), 0)
        T.step = np.where(leaf & box, np.maximum(T.step, most - 0.5), T.step)
    for name, low in DARK_FROM.items():
        if name in T.names:
            here = box & (T.name == T.index(name))
            T.step = np.where(here, np.maximum(T.step, low + 0.4), T.step)


def specks(T, below, most=8):
    """Fill every patch of sky above row `below` smaller than `most` pixels (four-connected) with a crown tone: lone sky pixels among leaves read as stars or letters."""
    sky = T.isa('vt_day') & (YY < below)
    seen = np.zeros((N, N), bool)
    for y0 in range(N):
        for x0 in range(N):
            if not sky[y0, x0] or seen[y0, x0]:
                continue
            todo, part = [(y0, x0)], []
            seen[y0, x0] = True
            while todo:
                y, x = todo.pop()
                part.append((y, x))
                for yy, xx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                    if 0 <= yy < N and 0 <= xx < N and sky[yy, xx] and not seen[yy, xx]:
                        seen[yy, xx] = True
                        todo.append((yy, xx))
            if len(part) < most:
                for y, x in part:
                    T.step[y, x], T.name[y, x] = 5.0, T.index('vt_butter')


def holes(T, P):
    """A few holes of sky in the crowns: hand-laid irregular blobs (column, row, half width, half height), their edges broken by smooth noise, each ringed by a lit edge of leaves."""
    for i, (x, y, a, b) in enumerate(P['holes']):
        d = np.hypot((XX - x) / a, (YY - y) / b) + 0.35 * (vn(XX, YY, 1.6, 90 + i) - 0.5)
        crown = T.isa(*CROWN_RAMPS)
        sky = (d < 1) & crown
        s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
        T.put(sky, 'vt_day', whole(s + 0.6, 4))
        ring = (d >= 1) & (d < 1.35) & crown & (YY < y + 0.3 * b)
        T.step = np.where(ring, np.maximum(T.step, 6.0), T.step)


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        V = View(P)
        T = Tones()
        T.depth = np.full((N, N), np.inf)
        woods(T, V, P)
        ground(T, V, P)
        wall(T, V, P)
        trees(T, V, P)
        mailbox(T, V, P)
        specks(T, P['deep_top'])
        holes(T, P)
        uncross(T)
        if not art:
            text_ground(T)
        T.V = V
        _STILL[art] = T
    return _STILL[art]


def scene(art, p=0):
    P = PLAN[art]
    T0 = still(art)
    T = T0.copy()
    T.depth = T0.depth.copy()
    drift(T, P, p)
    fox(T, T0.V, P, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lane')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('vt_butter', i / 10))) for t in TEXT for i in range(42, 101)) >= 4.55
    skies = {'yellow canopy': [(0, pk.shade('vt_butter', 4.2)), (63, pk.shade('vt_butter', 4.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
