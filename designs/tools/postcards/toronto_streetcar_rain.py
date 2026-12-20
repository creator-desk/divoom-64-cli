"""toronto-streetcar-rain: a red and cream streetcar hums through a wet Toronto street at dusk, brick shopfronts glowing, umbrellas, leaves on the tracks; Ontario, on a 64x64 LED panel.

The picture. A wet street of brick shopfronts in Toronto at dusk in October, in the rain, seen from the kerb as a red and cream streetcar comes along it toward us on the near track. We see the
car three-quarters on: its front with a wide windscreen, the lit cabin low behind the glass and one headlight; its long side with a cream belt and a cream band under the roof, warm lit windows with a
few passengers' heads in them, dark folding doors; its pole leaning back from the roof to the wire. It carries no number, no route sign and no mark. The two trolley wires run off over the tracks to the
far end of the street. Along the far side and ours, rows of three-storey brick fronts, each with a lit shop window under a blank awning of its own colour and lit or dark windows above, run to the
vanishing point; none carries a sign. The road and the sidewalks are wet: the car, the shop windows and the sky lie in them, broken by ripples. Two people walk the far sidewalk under plain umbrellas,
dark against the lit windows. A few scarlet and gold leaves lie stuck to the rails. Thin rain falls in slow, sparse streaks.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The camera rides beside the car, so the car stays still and sharp while the street flows past it: the shopfronts, the
leaves and the reflections slide back toward the far end, one row of three fronts (16 m) a loop, which brings frame 47 back to frame 0. The walkers keep pace with the car, stepping, and the rain falls.
In the art a span wire from the far fronts comes past once a loop and ends at the wire over the car.

The face. The clock sits in the dark rainy sky. Above row 28 between the side columns only the sky, the still wires and a plain brick wall with two string courses are seen, all the same all
along the street, so nothing there changes; no rain falls there and the span wire is left out. The car, the shops, the walkers and the street lie below.

Scale (a person is 1.7 m). Everything is ray-traced through a pinhole camera 1.6 m up at the kerb, turned 24 degrees to the left, f = 62 px (the face 46). The car is 2.54 m wide, 3.5 m to its roof
and 13 m long; its front, 7.6 m from the eye, is 16 px wide and 26 rows tall in the art (6.4 px a metre). The walkers are on the far sidewalk about 16 m off, where a person is 6.6 rows: drawn 7, under
an umbrella 1 m across (6 px). The fronts opposite stand eleven metres to the eye's left, each 4.6-6.0 m wide and 8.2-11.6 m tall (6.6 m on the face). The street flows 0.5 m a pose, 1.7 m a second, a
streetcar in slow traffic.

Ramps (on_*) and the helpers beat, vn, ease, colours, whole and veil are copied from the opener (algonquin_canoe_maples.py on ontario-a). Its rain is redrawn here as a sparser, fainter mask, laid as
a veil of at most 0.2 so no streak jumps 20 L*. The street is traced in 3 x 3 rays a pixel and averaged where it moves, so the flow is smooth; the still car is traced from one ray a pixel, so it stays
sharp.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'toronto-streetcar-rain'
FRAMES, SPEED_MS = 48, 200
META = {"title": "Streetcar in the Rain", "category": "creative",
        "description": "A red and cream streetcar hums through a wet Toronto street at dusk, brick shopfronts glowing in the rain, people walking under umbrellas and autumn leaves on the tracks. "
                       "#ontario #toronto #pixelart"}
# the series' light text pair, for dusk, rain and night (from the opener)
TEXT_LIGHT = ('#FFF8EC', '#FFD266')

pk.register_ramps({
    # ---- skies
    # clear autumn blue: deep blue (0-2), blue (3-5), pale blue (6-8), haze (9-10)
    'on_day': pk.make_ramp(['#163A98', '#2858BA', '#4A84D4', '#88B4E6', '#C6DEF2', '#F4F2EA']),
    # soft overcast and cloud-broken day: slate (0-3), grey lilac (4-6), pearl (7-10)
    'on_overcast': pk.make_ramp(['#2C3252', '#4E5676', '#7A829E', '#A8AEC4', '#D2D4E0', '#F6F4F0']),
    # sunset and dusk to blue hour: indigo (0-2), violet (3-4), rose (5-6), coral (7-8), gold (9-10)
    'on_dusk': pk.make_ramp(['#121848', '#302E70', '#644488', '#BC5E80', '#F49870', '#FFDCA2']),
    # rain at dusk: ink (0-2), slate (3-5), wet grey (6-8), pale (9-10)
    'on_rain': pk.make_ramp(['#0C1224', '#1C263E', '#323E5A', '#545E7A', '#8A90A6', '#C8C8D0']),
    # starry night: ink (0-2), night blue (3-5), stars and the moon (8-10)
    'on_night': pk.make_ramp(['#04061A', '#0A1236', '#162652', '#30467C', '#7A8CBC', '#EEF0FF']),
    # far hills in haze: blue (0-3), mauve (4-6), pale haze (7-10)
    'on_haze': pk.make_ramp(['#2A3468', '#4A5486', '#76739C', '#A496AE', '#CCBCC6', '#EEE4E6']),
    # ---- trees
    # scarlet maple: crimson shade (0-2), red (3-4), scarlet (5-6), vermilion lit (7-8), coral (9-10)
    'on_scarlet': pk.make_ramp(['#2C0C28', '#64142E', '#A8202C', '#E0382A', '#FF7A4C', '#FFD0AE']),
    # orange maple: brown shade (0-2), rust (3-4), orange (5-6), amber lit (7-8), cream (9-10)
    'on_ember': pk.make_ramp(['#34122A', '#782A28', '#C04E20', '#F2841E', '#FFB64E', '#FFE8B2']),
    # gold maple, birch and aspen gold: olive shade (0-2), ochre (3-4), gold (5-6), lemon lit (7-10)
    'on_gold': pk.make_ramp(['#382A28', '#785424', '#BC8A1C', '#ECBC2A', '#FFE07A', '#FFF6D2']),
    # dark spruce: blue black (0-2), dark green (3-5), lit needles (6-8), frost (9-10)
    'on_spruce': pk.make_ramp(['#08121E', '#0E2430', '#1A3C40', '#2C5A4E', '#5A8670', '#A8C8A8']),
    # cedar and white pine, greener: (0-2) shade, (3-5) green, (6-10) lit
    'on_pine': pk.make_ramp(['#0E1A16', '#1C3224', '#2E5030', '#4C743A', '#84A458', '#D0E0A0']),
    # birch bark, white paint: blue grey (0-3), grey (4-6), white (7-10)
    'on_birch': pk.make_ramp(['#2A2C3E', '#585C72', '#9294A8', '#C8C8D2', '#ECEAE6', '#FFFFFA']),
    # blueberry scrub, sumac: deep wine (0-2), crimson (3-5), rose lit (6-10)
    'on_scrub': pk.make_ramp(['#200C22', '#4A1430', '#7E1E36', '#B23440', '#E46C5C', '#FFC0A4']),
    # ---- water
    # deep lake blue: ink (0-2), deep blue (3-5), blue (6-7), pale shine (8-10)
    'on_lake': pk.make_ramp(['#060C26', '#0C1C44', '#183264', '#2C528C', '#6A90C0', '#C8DCF0']),
    # turquoise shallows: deep teal (0-2), teal (3-5), turquoise (6-8), foam (9-10)
    'on_shallows': pk.make_ramp(['#0C283C', '#125866', '#1C8C90', '#4CBEB2', '#A0E6D6', '#EEFFF6']),
    # ---- rock
    # pink granite, with grey blue in its cracks and shade: blue grey (0-2), mauve (3-4), pink (5-7), pale (8-10)
    'on_granite': pk.make_ramp(['#1E2236', '#464A64', '#80707E', '#B88A88', '#E0B4A4', '#FAE2D4']),
    # grey granite and slate: (0-2) shade, (3-6) grey, (7-10) lit
    'on_greystone': pk.make_ramp(['#1A1E2E', '#3C4256', '#666E86', '#96A0B2', '#C8CED8', '#F2F4F6']),
    # white quartzite (Killarney): blue shade (0-3), pale grey (4-6), white (7-10)
    'on_quartzite': pk.make_ramp(['#383C5A', '#747A98', '#AEB4CA', '#DCE0EA', '#F4F4F6', '#FFFFFF']),
    # white limestone (Niagara escarpment, Bruce): warm grey shade (0-3), buff (4-6), cream (7-10)
    'on_limestone': pk.make_ramp(['#383230', '#6C6258', '#9E9482', '#CCC2AC', '#ECE4CE', '#FFFAEE']),
    # ---- town
    # wet street at dusk: ink (0-2), slate (3-5), sheen (6-10)
    'on_wet': pk.make_ramp(['#0A0C16', '#1A1E2E', '#2E3446', '#4C5266', '#7E8296', '#C4C6D0']),
    # red brick: shade (0-2), brick (3-5), lit (6-10)
    'on_brick': pk.make_ramp(['#24101A', '#5A1E22', '#8E3428', '#BE5A3A', '#E08E64', '#F8CCA8']),
    # warm lamplight, lit windows: dim (0-3), amber (4-6), bright (7-10)
    'on_lamp': pk.make_ramp(['#3A1E24', '#8A4422', '#D88A2A', '#FFC24E', '#FFE69A', '#FFFCE8']),
    # mist, steam, spray (laid as a veil toward one pale step)
    'on_mist': pk.make_ramp(['#5A6890', '#8A96B4', '#B6BED2', '#DCE0EA', '#F2F2F4', '#FFFFFF']),
    # ---- things and people (cloth, skin, wood, steel), copied from Idaho's opener with their names changed
    'on_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'on_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    'on_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'on_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'on_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'on_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'on_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    'on_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    'on_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    'on_wood': pk.make_ramp(['#1C1424', '#3E2C34', '#6A4A40', '#9A7054', '#C8A07C', '#F0D6B4']),
    'on_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
})
FINE = ('on_day', 'on_overcast', 'on_dusk', 'on_rain', 'on_night', 'on_haze', 'on_lake')      # ramps laid in quarter steps; the others in half steps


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


def veil(im, thick, ramp='on_mist', step=8.0, most=0.85, levels=6):
    """Lay mist over a coloured picture as a veil: each pixel mixed toward one pale step of its ramp by its thickness, in a few fixed levels so nothing shimmers."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]


# ---- the camera rides beside the streetcar: a pinhole camera turned left by `yaw`, its eye `eye` m up; the car is still in the picture and the street flows past

LOOP = 16.0                            # metres of street that pass in one loop: one row of three shopfronts
SPEED = LOOP / BEATS                   # 0.5 m a pose: 1.7 m a second, a streetcar in slow traffic; the walkers keep pace with it


def rays(cam, sub):
    """The rays of the panel's pixels, `sub` x `sub` samples a pixel: the eye and the directions (3, N*sub, N*sub)."""
    k = (np.arange(N * sub) + 0.5) / sub - 0.5
    yy, xx = np.meshgrid(k, k, indexing='ij')
    th, f, h, pos = cam['yaw'], cam['f'], cam['H'], cam['pos']
    dx, dy = (xx - 31.5) / f, -(yy - h) / f
    s, c = np.sin(th), np.cos(th)
    return np.array(pos, float), np.stack([c * dx - s, dy, s * dx + c])


def project(cam, X, Y, Z):
    """Where a point of the street (in the camera's frame) falls on the panel: (column, row), or None behind the eye."""
    th, f, h, pos = cam['yaw'], cam['f'], cam['H'], cam['pos']
    v = np.array([X, Y, Z], float) - np.array(pos, float)
    s, c = np.sin(th), np.cos(th)
    zc = -s * v[0] + c * v[2]
    if zc <= 0.1:
        return None
    return 31.5 + f * (c * v[0] + s * v[2]) / zc, h - f * v[1] / zc


def pvn(x, zw, scale, seed):
    """Value noise across the street (x) and along it (zw), repeating every LOOP metres along it with no seam: two copies a loop apart, crossfaded along the loop."""
    u = np.mod(zw, LOOP)
    w = u / LOOP
    return (1 - w) * vn(x, u, scale, seed) + w * vn(x, u - LOOP, scale, seed)


def mix(a, b, t):
    t = np.asarray(t, float)[..., None] if np.ndim(t) else t
    return a * (1 - t) + b * t


def col(name, step, shape):
    return colours(name, np.broadcast_to(np.asarray(step, float), shape))


# ---- the street's surfaces, each a plane: (rgb, distance, what) for every ray

def sky_rgb(D, art):
    """The rainy dusk sky: low cloud lit mauve from the city below, darkening upward."""
    up = np.clip(D[1] / np.hypot(D[0], D[2]), -0.2, 1.2)
    rain = col('on_rain', 3.2 - 2.6 * up, up.shape)
    dusk = col('on_dusk', 3.8 - 2.0 * up, up.shape)
    return mix(rain, dusk, np.clip(0.55 - 1.6 * up, 0, 0.55))


def shopfronts(Zw, Y, side, art):
    """A row of three brick shopfronts along one side of the street, repeating every LOOP metres: a lit shop window on each ground floor under a blank coloured awning, upper windows lit or
    dark, a pale cornice; above the cornice, None (sky)."""
    P = PLAN[art]
    u = np.mod(Zw + (5.3 if side else 0.0), LOOP)
    edges = np.cumsum([0] + [b[0] for b in BUILDINGS])
    i = np.clip(np.searchsorted(edges, u, side='right') - 1, 0, len(BUILDINGS) - 1)
    w = np.array([b[0] for b in BUILDINGS])[i]
    height = np.array([min(b[1], P['tallest']) for b in BUILDINGS])[i]
    light = np.array([b[2] for b in BUILDINGS])[i]
    a = u - edges[i]                                                  # metres along this front
    shape = u.shape
    upper = Y >= 3.25
    if not art:                                                       # the face: one even wall above the shops, the same all along, so nothing above them moves beside the clock
        height = np.full(shape, P['tallest'])
        light = np.where(upper, 0.0, light)
    grain = 0.5 * (pvn(Y, Zw, 2.0 / 3, 7) - 0.5) * (art | ~upper)
    out = col('on_brick', 3.2 + light + grain, shape)
    pier = ((a < 0.35) | (a > w - 0.35)) & (art | ~upper)
    win = ~pier & (Y > 0.45) & (Y < 2.75)
    door = win & (a > w - 1.55)
    glow = 5.2 + 0.8 * (Y < 1.6) + 0.5 * (i == 1) - 0.4 * (i == 2)
    out = np.where(win[..., None], col('on_lamp', np.where(door, 3.4, glow), shape), out)
    awn = ~pier & (Y >= 2.75) & (Y < 3.25)
    awn_ramp = [('on_spruce', 3.0), ('on_red', 2.4), ('on_denim', 1.6)]
    for k, (r, s) in enumerate(awn_ramp):
        out = np.where((awn & (i == k))[..., None], col(r, s, shape), out)
    out = np.where(((Y < 0.45) & ~pier)[..., None], col('on_greystone', 2.2, shape), out)
    for y0 in ((4.0, 6.9) if art else ()):
        for k0 in (0.25, 0.62):
            wx = (np.abs(a / w - k0) < 0.13) & (Y > y0) & (Y < y0 + 1.5) & (Y < height - 0.8)
            lit = ((i * 7 + int(y0) * 3 + int(k0 * 10)) % 3) != 0
            out = np.where((wx & lit)[..., None], col('on_lamp', 4.2, shape), out)
            out = np.where((wx & ~lit)[..., None], col('on_wet', 1.0, shape), out)
    if not art:
        for yc in (4.3, 5.5):
            out = np.where((upper & (np.abs(Y - yc) < 0.12))[..., None], col('on_brick', 2.0, shape), out)
    corn = (Y > height - 0.45) & (Y <= height)
    out = np.where(corn[..., None], col('on_limestone', 3.6, shape), out)
    return out, Y <= height


def ground_rgb(X, Zw, art):
    """The street: wet asphalt, two tracks of bright rails, kerbs and wet grey sidewalks; leaves on the rails."""
    shape = X.shape
    road = (X > P_ROAD[0]) & (X < P_ROAD[1])
    base = np.where(road, 1.4 + 0.6 * (pvn(X * 2.0 / 0.7, Zw, 2.0 / 0.7, 21) > 0.62), 2.2)
    out = np.where(road[..., None], col('on_wet', base, shape), col('on_greystone', base, shape))
    rail = np.zeros(shape, bool)
    for r in RAILS:
        rail |= np.abs(X - r) < 0.045
    out = np.where(rail[..., None], col('on_steel', 5.6, shape), out)
    kerb = (np.abs(X - P_ROAD[0]) < 0.12) | (np.abs(X - P_ROAD[1]) < 0.12)
    out = np.where(kerb[..., None], col('on_greystone', 4.4, shape), out)
    return out, road, rail


def car_planes():
    """The streetcar's two faces we see, in the camera's frame: (axis, value, mask of the hit, painter)."""
    x0, x1, z0, z1 = CAR['x0'], CAR['x1'], CAR['z0'], CAR['z1']
    return [(2, z0, lambda X, Y, Z: (X > x0) & (X < x1) & (Y > 0.0) & (Y < CAR['roof'] - 0.6 * ease((np.abs(X - (x0 + x1) / 2) - 0.75) / 0.5) * 0.25), 'front'),
            (0, x1, lambda X, Y, Z: (Z > z0) & (Z < z1) & (Y > 0.0) & (Y < CAR['roof']), 'side')]


def car_rgb(which, X, Y, Z):
    """The car's paint: red below and above, a cream belt and window band frame, warm lit windows with dark posts, a dark windscreen with one pale glint, one headlight; no number or sign."""
    shape = X.shape
    r = CAR['roof']
    lit = 4.6 if which == 'front' else 4.0 - 0.05 * (Z - CAR['z0'])
    out = col('on_red', lit, shape)
    skirt = Y < 0.45
    out = np.where(skirt[..., None], col('on_steel', 1.0, shape), out)
    belt = (Y > 1.05) & (Y < 1.35)
    out = np.where(belt[..., None], col('on_limestone', 7.6 if which == 'front' else 6.8, shape), out)
    top = (Y > r - 0.5) & (Y < r - 0.22)
    out = np.where(top[..., None], col('on_limestone', 7.0 if which == 'front' else 6.2, shape), out)
    if which == 'front':
        mid = (CAR['x0'] + CAR['x1']) / 2
        screen = (Y > 1.55) & (Y < r - 0.65) & (np.abs(X - mid) < 1.0)
        out = np.where(screen[..., None], col('on_steel', 1.6, shape), out)
        cab = screen & (Y < 2.15)                                     # the lit cabin seen low through the glass
        out = np.where(cab[..., None], col('on_lamp', 3.2, shape), out)
        glint = screen & (Y > r - 1.0) & (X > mid + 0.45)
        out = np.where(glint[..., None], col('on_steel', 4.6, shape), out)
        head = (np.abs(X - mid) < 0.22) & (np.abs(Y - 0.75) < 0.2)
        out = np.where(head[..., None], col('on_lamp', 9.2, shape), out)
    else:
        a = Z - CAR['z0']
        band = (Y > 1.55) & (Y < r - 0.65)
        post = np.mod(a - 0.4, 1.9) < 0.32
        door = (a > 0.5) & (a < 1.75)
        glass = band & ~post
        out = np.where(glass[..., None], col('on_lamp', 4.8, shape), out)
        doorg = door & (Y > 0.5) & (Y < r - 0.65)
        out = np.where(doorg[..., None], col('on_steel', 1.4, shape), out)          # the folding doors, dark glass, the belt stopping at them
        out = np.where((doorg & (Y > 1.55))[..., None], col('on_lamp', 2.8, shape), out)
        heads = glass & (Y < 2.05) & (np.mod(a * 1.7 + 0.3, 3.2) < 0.55) & (a > 2.5)
        out = np.where(heads[..., None], col('on_fur', 1.4, shape), out)
    return out


def trace(Pt, D, p, art, bounce=0):
    """Colour and distance of each ray through the street at pose p; a ray that meets the wet road turns up again and brings back what it sees, darkened and rippled."""
    shape = D.shape[1:]
    best = np.full(shape, np.inf)
    rgbs = sky_rgb(D, art)
    what = np.zeros(shape, int)                                       # 0 sky, 1 fronts, 2 ground, 3 car
    flow = SPEED * p

    def hit(axis, value):
        with np.errstate(divide='ignore', invalid='ignore'):
            t = (value - Pt[axis]) / D[axis]
        t = np.where(np.isfinite(t) & (t > 1e-3), t, np.inf)
        return t, [Pt[i] + t * D[i] for i in range(3)]

    for side, xf in ((False, FRONTS[0]), (True, FRONTS[1])):
        t, (X, Y, Z) = hit(0, xf)
        Yc = np.where(np.isfinite(t), Y, -1.0)
        c, on = shopfronts(np.where(np.isfinite(t), Z, 0) - flow, Yc, side, art)
        m = on & (Yc >= 0) & (t < best)
        rgbs = np.where(m[..., None], c, rgbs)
        best = np.where(m, t, best)
        what = np.where(m, 1, what)
    for axis, value, mask, which in car_planes():
        t, (X, Y, Z) = hit(axis, value)
        ok = np.isfinite(t)
        Xs, Ys, Zs = (np.where(ok, v, 0.0) for v in (X, Y, Z))
        m = ok & mask(Xs, Ys, Zs) & (t < best)
        if m.any():
            rgbs = np.where(m[..., None], car_rgb(which, Xs, Ys, Zs), rgbs)
            best = np.where(m, t, best)
            what = np.where(m, 3, what)
    t, (X, Y, Z) = hit(1, 0.0)
    m = np.isfinite(t) & (t < best)
    if m.any():
        Xs, Zs = np.where(m, X, 0.0), np.where(m, Z, 0.0)
        c, road, rail = ground_rgb(Xs, Zs - flow, art)
        if bounce == 0:
            ripple = 0.035 * (pvn(Xs * 3.75, Zs - flow, 1.0 / 0.8, 31) - 0.5)
            R = np.stack([D[0], -D[1] + ripple, D[2]])
            Pg = np.stack([Xs, np.zeros(shape), Zs])
            back, _, _ = trace_from(Pg, R, p, art)
            k = np.where(road, 0.55, 0.3)[..., None] * np.clip(1.4 - 0.02 * t, 0.4, 1.0)[..., None]
            c = c * (1 - k) + back * k * 0.8
        rgbs = np.where(m[..., None], c, rgbs)
        best = np.where(m, t, best)
        what = np.where(m, 2, what)
    return rgbs, best, what


def trace_from(Pg, R, p, art):
    """A reflected ray from points on the road (each its own start): the same street with no road under it."""
    shape = R.shape[1:]
    best = np.full(shape, np.inf)
    rgbs = sky_rgb(R, art)
    flow = SPEED * p
    for side, xf in ((False, FRONTS[0]), (True, FRONTS[1])):
        with np.errstate(divide='ignore', invalid='ignore'):
            t = (xf - Pg[0]) / R[0]
        t = np.where(np.isfinite(t) & (t > 1e-3), t, np.inf)
        ok = np.isfinite(t)
        Y = np.where(ok, Pg[1] + t * R[1], -1.0)
        Z = np.where(ok, Pg[2] + t * R[2], 0.0)
        c, on = shopfronts(Z - flow, Y, side, art)
        m = on & (Y >= 0) & (t < best)
        rgbs = np.where(m[..., None], c, rgbs)
        best = np.where(m, t, best)
    for axis, value, mask, which in car_planes():
        with np.errstate(divide='ignore', invalid='ignore'):
            t = (value - Pg[axis]) / R[axis]
        t = np.where(np.isfinite(t) & (t > 1e-3), t, np.inf)
        ok = np.isfinite(t)
        Xs, Ys, Zs = (np.where(ok, Pg[i] + t * R[i], 0.0) for i in range(3))
        m = ok & mask(Xs, Ys, Zs) & (t < best)
        if m.any():
            rgbs = np.where(m[..., None], car_rgb(which, Xs, Ys, Zs), rgbs)
            best = np.where(m, t, best)
    return rgbs, best, None


def street_at(p, art):
    """The street at pose p, three by three rays a pixel averaged where the street flows, the still car sharp from one ray at each pixel's middle."""
    cam = PLAN[art]['cam']
    P3, D3 = rays(cam, 3)
    c3, _, _ = trace(P3, D3, p, art)
    soft = c3.reshape(N, 3, N, 3, 3).mean((1, 3))
    P1, D1 = rays(cam, 1)
    c1, d1, w1 = trace(P1, D1, p, art)
    return np.where((w1 == 3)[..., None], c1, soft), w1, d1


# ---- what is drawn over the street, sharp: wires, the pole, a span wire, the walkers, leaves, rain

def line3(im, cam, a, b, name, step, n=400, skip=None, depth=None):
    """A thin straight line between two points of the street, one pixel wide, drawn where no `skip` pixel is and, given the street's `depth` at each pixel, only where nothing nearer stands."""
    c = colours(name, np.array([step]))[0]
    seen = set()
    for t in np.linspace(0, 1, n):
        q = project(cam, *(np.array(a) + t * (np.array(b) - np.array(a))))
        if q is None:
            continue
        x, y = int(round(q[0])), int(round(q[1]))
        pt = np.array(a) + t * (np.array(b) - np.array(a))
        far = np.linalg.norm(pt - np.array(cam['pos'], float))
        if 0 <= x < N and 0 <= y < N and (x, y) not in seen and (skip is None or not skip[y, x]) and (depth is None or far < depth[y, x] * 1.0):
            im[y, x] = c
            seen.add((x, y))
    return seen


def wires(im, cam, art, p, car, depth):
    """The two trolley wires over the tracks, far into the street; the car's pole leaning back from its roof to the wire; in the art one span wire a loop, from the far fronts to the wire over
    the car, ending there so no wire crosses another square."""
    for x in (TRACKS[0], TRACKS[1]):
        line3(im, cam, (x, WIRE, 1.5), (x, WIRE, 400.0), 'on_steel', 0.6, n=3000, depth=depth)
    x = TRACKS[0]
    line3(im, cam, (x, CAR['roof'], CAR['z1'] - 2.0), (x, WIRE, CAR['z1'] + 2.6), 'on_steel', 4.2)
    if art:
        for k in range(-1, 5):
            z = 6.0 + k * LOOP + SPEED * p
            line3(im, cam, (FRONTS[0], 7.0, z), (TRACKS[0], WIRE + 0.05, z), 'on_steel', 0.8, skip=car)


# a walker under an umbrella, from the side, walking left with the car: U umbrella lit, u umbrella, h hair, S lit cheek, z skin, | the umbrella's handle, c coat, C the sleeve, a the hand on the
# handle, l legs, b shoes
WALKER = {0: ['..UU..',
              '.UUUU.',
              'uuuuuu',
              '....|.',
              '..hh|.',
              '..Sz|.',
              '..cCa.',
              '..cc..',
              '..cc..',
              '..l.l.',
              '.b..b.'],
          1: ['..UU..',
              '.UUUU.',
              'uuuuuu',
              '....|.',
              '..hh|.',
              '..Sz|.',
              '..cCa.',
              '..cc..',
              '..cc..',
              '...l..',
              '...bb.']}


def walkers(im, cam, art, p, car):
    for i, w in enumerate(PLAN[art]['walkers']):
        x, y, inkset, phase = w
        rows = WALKER[((p + phase) // 2) % 2]
        if not art:
            rows = rows[1:7] + rows[8:]                               # two rows shorter on the face, where the far sidewalk is farther
        ink = WALKER_INKS[inkset]
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch in ink:
                    xx, yy = x + k, y - len(rows) + 1 + j
                    if 0 <= xx < N and 0 <= yy < N and not car[yy, xx]:
                        im[yy, xx] = colours(ink[ch][0], np.array([ink[ch][1]]))[0]


def leaves(im, cam, p, car):
    """A few scarlet and gold leaves stuck to the wet rails, riding past with the street."""
    for i, (rail, zw, name, step) in enumerate(LEAVES):
        for k in range(-1, 6):
            q = project(cam, RAILS[rail], 0.0, zw + k * LOOP + SPEED * p)
            if q is None:
                continue
            x, y = int(round(q[0])), int(round(q[1]))
            if 0 <= x < N and 0 <= y < N and not car[y, x]:
                im[y, x] = colours(name, np.array([step]))[0]


def rain_veil(im, art, p):
    """Slow, sparse rain: short leaning streaks laid as a thin veil, so each lights its pixels only a little; on the face none crosses the clock's sky."""
    m = rain(p, gap=8, keep=0.78)
    if not art:
        m &= ~((XX >= 10) & (XX <= 54) & (YY <= 28))
    return veil(im, m * 1.0, 'on_rain', 8.0, most=0.2, levels=6)


def rain(p, slope=0.3, gap=8, keep=0.78, seed=13):
    """Rain at pose p as a mask: thin streaks two pixels long leaning with the wind, `gap` px apart along each column, falling two rows a pose (a whole number of gaps a loop); only the columns whose
    hash passes `keep` carry any."""
    lane = (XX * 3 + np.floor(_hash(XX, 0 * XX, seed) * gap)).astype(int)
    y = (YY - slope * XX - 2 * p + lane) % (gap * 2)
    return (y < 2) & (_hash(XX, 0 * XX, seed + 1) > keep)


# ---- the street, measured (metres; the camera's frame moves with the car, z along the street away from us)

TRACKS = (-1.55, -4.6)                 # the car's track and the other
RAILS = (-2.27, -0.83, -5.32, -3.88)
P_ROAD = (-6.8, 3.6)                   # kerbs
FRONTS = (-8.2, 6.6)                   # shopfronts on the far side and ours
WIRE = 5.6
CAR = dict(x0=-2.82, x1=-0.28, z0=7.0, z1=20.0, roof=3.5)
# the three shopfronts in a row: (width, height, brick lightness)
BUILDINGS = [(5.4, 10.5, 0.4), (4.6, 8.2, -0.4), (6.0, 11.6, 0.0)]
LEAVES = [(1, 3.0, 'on_scarlet', 6.0), (0, 7.5, 'on_gold', 7.0), (3, 11.0, 'on_scarlet', 5.4), (2, 5.0, 'on_ember', 6.4), (1, 12.5, 'on_gold', 6.4)]
WALKER_INKS = {
    'teal': {'U': ('on_teal', 5.6), 'u': ('on_teal', 3.4), '|': ('on_steel', 1.0), 'h': ('on_fur', 0.6), 'S': ('on_skin', 4.6), 'z': ('on_skin', 3.6),
             'c': ('on_plum', 2.0), 'C': ('on_plum', 3.6), 'a': ('on_skin', 4.0), 'l': ('on_steel', 1.0), 'b': ('on_steel', 0.6)},
    'navy': {'U': ('on_denim', 3.4), 'u': ('on_denim', 1.4), '|': ('on_steel', 1.0), 'h': ('on_fur', 3.0), 'S': ('on_skin', 7.6), 'z': ('on_skin', 6.6),
             'c': ('on_scrub', 2.4), 'C': ('on_scrub', 4.0), 'a': ('on_skin', 7.0), 'l': ('on_steel', 1.2), 'b': ('on_steel', 0.6)},
}

PLAN = {
    True: dict(cam=dict(yaw=np.radians(24), f=62.0, H=30.0, pos=(3.0, 1.6, 0.0)), tallest=12.0, walkers=[(0, 36, 'teal', 0), (8, 35, 'navy', 1)]),
    False: dict(cam=dict(yaw=np.radians(24), f=46.0, H=42.0, pos=(3.0, 1.6, -1.0)), tallest=6.6, walkers=[(2, 47, 'teal', 0), (9, 46, 'navy', 1)]),
}


def frame_at(p, art):
    cam = PLAN[art]['cam']
    im, what, depth = street_at(p, art)
    car = what == 3
    wires(im, cam, art, p, car, depth)
    leaves(im, cam, p, car)
    walkers(im, cam, art, p, car)
    return rain_veil(im, art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'street')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_rain', i / 10))) for t in TEXT_LIGHT for i in range(0, 60)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 46)) >= 4.55
    skies = {'toronto rain': [(y, hexc(sky_rgb(rays(PLAN[False]['cam'], 1)[1][:, y:y + 1, 31:32], False)[0, 0])) for y in (0, 8, 16, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED_MS, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
