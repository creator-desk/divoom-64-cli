"""The Sombrero: the Sombrero Galaxy (M104) almost edge on, a broad glowing bulge cut by a thin bright disc with one dark brim of dust, in a faint halo of star clusters. Galaxies and Nebulae series.

The picture: the disc is tipped 84 degrees from face on, so it is a narrow lens of light on a slant of about one row in seven, four pixels deep at the middle and thinning to faint, broken tips that run off the panel in the art and end just inside it on the face. The bulge is old stars and the biggest light here: a wide oval, the same width above the disc and below it, soft gold inside and rose brown at its edge, round a small cream core. One ring of dust lies in the disc. Its near half, the lower one, is the brim: one unbroken dark curve in front of the disc and the bulge, two pixels deep at the middle and one towards the ends, bowed a little downward, its edge ragged with a few small knots. Its far half is a faint brown line behind the core, and the two meet at the ends. Thirteen or fourteen globular clusters lie round the bulge, closer together near it: small warm points, softer than the few white stars. Space is plain deep violet.

The story, one a loop: stillness; then a light runs slowly along the disc behind the brim from the left end to the right, so that the brim and its knots stand out black against it; the clusters above and below brighten a few at a time after it has passed and sink again; all is still. The galaxy does not turn.

Facts: tilt 84 degrees; the disc nearly 9 arcminutes long, the whole about 3.5 across; the dust ring's radius about 2.4 to 2.8 arcminutes; between 1,200 and 2,000 globular clusters, crowded towards the bulge. North is up and the dust passes below the core, as in the sky. Bent: the dust ring is drawn wide (3.95 arcminutes) so that the brim runs nearly the whole length of the disc; the disc is thinner than the tilt gives and its centre line bends by a pixel towards the ends; the galaxy lies almost level in the sky and is turned about eight degrees here; the clusters are far fewer and far larger than life; the colours are stronger than the eye sees; light does cross the disc, but over many thousands of years, and no such wave is seen.

From the opener, Andromeda: the text pairs, the gx_ ramps, SAFE and SAFE_LIGHT, and beat, vn, ease, colours, quant, over, bell, clean, down and Disc. Its own: the ramp gx_sombrero_glow, and light_at, running, answer, galaxy and dot.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sombrero-galaxy'
FRAMES, SPEED = 48, 200
META = {"title": "The Sombrero", "category": "nature",
        "description": "The Sombrero Galaxy almost edge on: a broad glowing bulge, a thin bright disc with one dark brim of dust and a faint halo of star clusters, as a slow light runs along the disc. #galaxy #space #pixelart"}
# the series' light pair, for dark space: a clock in warm cream and a date in pale rose
TEXT_LIGHT = ('#FFF3DC', '#F6BFD6')
# the series' dark pair, for a bright field (a wall of glowing gas): a clock in violet ink and a date in deep wine
TEXT = ('#0C0A2C', '#460A2C')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # open space: violet black (0-1), deep violet blue (2-5), violet haze (6-8), pale haze (9-10)
    'gx_space': pk.make_ramp(['#07061A', '#120F33', '#1E1A4C', '#302A6C', '#4C4694', '#7C78BE']),
    # stars: dim violet grey (0-2), lilac grey (3-5), white (6-8), warm white (9-10)
    'gx_star': pk.make_ramp(['#221E4C', '#544E88', '#9690C4', '#DCDAF2', '#FFF8EA']),
    # old stars, a galaxy's core: plum (0-1), mauve brown (2-3), amber (4-5), gold (6-7), pale gold (8-9), cream (10)
    'gx_gold': pk.make_ramp(['#2A1B48', '#5E3A58', '#A8643E', '#E09C46', '#FFD27E', '#FFF6D8']),
    # young stars, a spiral arm: violet blue (0-2), blue (3-5), light blue (6-8), blue white (9-10)
    'gx_arm': pk.make_ramp(['#1E1A4C', '#2C3A86', '#4468C0', '#7CA4EA', '#B8D6FC', '#F0F8FF']),
    # glowing hydrogen: wine (0-1), deep rose (2-4), rose (5-7), pale rose (8-9), blush white (10)
    'gx_rose': pk.make_ramp(['#2A123C', '#661E56', '#B0386E', '#EC6C90', '#FFAEBC', '#FFEAE8']),
    # glowing oxygen: ink teal (0-1), deep teal (2-4), teal (5-7), pale teal (8-9), mint white (10)
    'gx_teal': pk.make_ramp(['#0E1A3C', '#12485E', '#1E8088', '#54BCB2', '#A4E6D4', '#EAFFF4']),
    # dust in front of light: violet black (0-2), umber plum (3-5), rust brown (6-8), lit tan (9-10)
    'gx_dust': pk.make_ramp(['#0C081E', '#1E1230', '#3A2038', '#643A3E', '#9C6448', '#D6A270']),
    # this galaxy's old stars, creamier than gx_gold: plum (0-1), rose brown (2-4), soft gold (5-7), cream (8-10)
    'gx_sombrero_glow': pk.make_ramp(['#271C49', '#573A5C', '#95645F', '#D09B70', '#F5D094', '#FFF6DC']),
})
# the lowest step of each ramp that may lie behind TEXT, and the highest that may lie behind TEXT_LIGHT, at 4.55:1 or better (None: no step may)
SAFE = {'gx_space': None, 'gx_star': 4.6, 'gx_gold': 4.9, 'gx_arm': 5.2, 'gx_rose': 5.6, 'gx_teal': 4.9, 'gx_dust': 8.9, 'gx_sombrero_glow': 5.0}
SAFE_LIGHT = {'gx_space': 8.3, 'gx_star': 2.5, 'gx_gold': 2.7, 'gx_arm': 3.0, 'gx_rose': 3.3, 'gx_teal': 2.8, 'gx_dust': 6.8, 'gx_sombrero_glow': 2.6}


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix) * 127.1 + np.asarray(iy) * 311.7 + seed * 74.7) * 43758.5453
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
    """The colour of a ramp at an array of steps, as float RGB."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def quant(v, per=4):
    """Round to 1/per: quarter steps for wide smooth fields keep the palette small and every change gentle."""
    return np.round(np.asarray(v) * per) / per


def over(im, colour, alpha):
    """Lay colour (an array or one RGB) over im by alpha (an array), in place."""
    a = np.clip(alpha, 0, 1)[..., None]
    im[:] = im * (1 - a) + np.asarray(colour, float) * a


# ---- the galaxy

FINE = 4                              # each pixel is the mean of FINE x FINE samples


class Disc:
    """A galaxy's disc seen at a tilt. (cx, cy): its centre in pixels; slant: the long axis' angle above level, in degrees; scale: pixels to an arcminute. For every sample: u, v, the place on the sky along the long axis (right) and the short one (towards the near side, down), in arcminutes."""

    def __init__(self, cx, cy, slant, scale):
        o = (np.arange(N * FINE) + 0.5) / FINE
        x, y = np.meshgrid(o - cx, o - cy)
        a = math.radians(slant)
        self.a, self.cx, self.cy, self.scale = a, cx, cy, scale
        self.u = (x * math.cos(a) - y * math.sin(a)) / scale
        self.v = (x * math.sin(a) + y * math.cos(a)) / scale


def down(a):
    """Samples to pixels: the mean of each FINE x FINE block."""
    return a.reshape(N, FINE, N, FINE).mean(axis=(1, 3))


def clean(a, low=0.09):
    """Cut the faint tail off an alpha, so that a glow ends on plain space and leaves no blotches there."""
    return np.clip((np.asarray(a) - low) / (1 - low), 0, 1)


def bell(x, w):
    return np.exp(-(x / w) ** 2)


RIM, RING = 4.25, 3.95                # the disc's edge and the dust ring's radius, in arcminutes
BEND = 0.0025                         # how much the centre line steepens towards both ends, so that the tapering edges keep climbing

# Knots on the dust brim: (u in arcminutes, half length, how far they stand out in pixels: up is negative)
KNOTS = ((-2.35, 0.20, 0.35), (-1.25, 0.16, -0.6), (0.85, 0.18, -0.65), (1.75, 0.24, 0.4), (2.75, 0.15, -0.4))

PLAN = {
    True: dict(disc=(30.0, 32.5, 8.13, 8.6), space=[(0, 3.5), (63, 4.7)],
               stars=((7, 7, 8.6, 'v'), (52, 5, 5.0, ''), (59, 50, 7.4, 'h'), (24, 60, 4.6, ''), (4, 55, 5.6, ''), (61, 13, 3.8, '')),
               clusters=((22, 12, 6.0, 'h'), (26, 7, 4.8, ''), (36, 10, 6.4, 'v'), (43, 14, 5.4, 'h'), (45, 19, 6.0, 'v'), (13, 19, 5.6, 'v'), (32, 2, 4.2, ''), (54, 20, 4.4, ''), (5, 25, 4.4, 'h'),
                         (19, 49, 6.2, 'h'), (14, 54, 4.6, ''), (30, 52, 5.4, 'v'), (40, 48, 6.0, 'h'), (36, 58, 4.4, ''))),
    False: dict(disc=(31.0, 45.1, 8.13, 7.6), space=[(0, 3.5), (63, 4.7)],
                stars=((4, 9, 7.6, 'v'), (60, 17, 4.6, ''), (5, 60, 5.6, 'h'), (59, 58, 4.2, '')),
                clusters=((19, 32, 6.0, 'v'), (13, 35, 4.8, ''), (41, 31, 6.0, 'h'), (47, 34, 5.0, 'v'), (8, 31, 4.4, ''), (34, 29, 4.6, ''), (57, 31, 4.4, 'h'), (4, 38, 4.2, ''),
                          (18, 58, 5.8, 'h'), (26, 62, 4.8, ''), (39, 60, 5.8, 'v'), (46, 57, 5.0, 'h'), (12, 55, 4.4, ''))),
}


def light_at(p):
    """The running light: its place along the disc in arcminutes, and its strength, 0..1. Quiet, from the left end to the right over poses 3 to 23, quiet."""
    return float(np.interp(p, [3, 23], [-5.2, 5.2])), float(np.interp(p, [0, 3, 6, 20, 24, 32], [0, 0, 1, 1, 0, 0]))


def running(u, p):
    """The lift of the running light at the place u along the disc: a soft front and a longer tail."""
    at, strong = light_at(p)
    d = u - at
    return strong * np.where(d > 0, bell(d, 0.75), bell(d, 1.55))


def answer(u, p):
    """How far a halo cluster above the place u has brightened: it follows the light by about three poses, and fades slowly."""
    since = p - (3 + (u + 5.2) / 10.4 * 20) - 1.0
    return float(ease(since / 3.0) * (1 - ease((since - 4.0) / 5.0))) if since > 0 else 0.0


def galaxy(im, g, p):
    """Lay the galaxy over im (fine samples, float RGB) at pose p."""
    u, s = g.u, g.scale
    v = (g.v + BEND * u ** 3)             # from the disc's centre line, down, in arcminutes
    y, k = v * s, s / 8.6                 # the same in pixels; k: this version's size against the art's
    lift = running(u, p)
    # the bulge: one broad oval, as wide below the disc as above it, soft gold inside and rose brown at its edge
    q = np.hypot(u / 2.35, g.v / 1.42) * (1 + 0.20 * (vn(u + 9, g.v + 9, 1.5, 3) - 0.5))
    under = 0.9 * ease(g.v / 0.9)
    near = np.exp(-(np.hypot(u, g.v * 1.15) / 0.27) ** 2.0)
    glow = np.exp(-(q / 0.80) ** 1.25)
    over(im, colours('gx_sombrero_glow', quant(2.7 + 6.7 * glow - under * glow + 0.9 * lift * bell(g.v, 0.8))), clean(2.1 * np.exp(-(q / 0.74) ** 1.25), 0.16))
    # the disc: a narrow lens, brightest at the core, dimmer and rosier outward, with a few brighter patches and broken tips
    t = np.clip(np.abs(u) / RIM, 0, 1)
    up, low = 1.5 * k * (1 - t ** 2) ** 0.7, 2.9 * k * (1 - t ** 2) ** 0.65
    patch = vn(u * 1.5, 0 * u, 0.8, 7)
    edge = ease((y + up) / 0.7 + 0.5) * ease((low - y) / 0.7 + 0.5)
    tips = 1 - ease((t - 0.72) / 0.28) * np.clip(0.35 + 1.1 * vn(u * 6, 0 * u, 1.5, 21), 0, 1)
    step = 9.3 - 4.0 * t ** 0.9 + 2.0 * (patch - 0.5) * ease(t * 4) + 2.6 * near + 3.4 * lift
    over(im, colours('gx_sombrero_glow', step), edge * tips * np.clip(0.98 - 0.15 * t + 0.2 * lift, 0, 1))
    # the dust ring: the far half a faint brown line, the near half one dark unbroken curve; they meet at the ends
    arc = np.sqrt(np.clip(1 - (u / RING) ** 2, 0, 1))
    ends = ease((RING - np.abs(u)) / 0.5)
    d = y + 1.9 * k * arc
    over(im, colours('gx_dust', np.full(u.shape, 5.0) + 1.2 * lift), 0.7 * ends * ease((0.6 - np.abs(d)) / 0.4 + 0.5) * np.clip(0.5 + vn(u * 4, 0 * u, 1.5, 13), 0, 1))
    half = 0.47 + 0.5 * arc
    top = -half + 0.3 * (vn(u * 7.0, 0 * u, 1.6, 11) - 0.5)
    foot = half + 0.3 * (vn(u * 6.0, 0 * u, 1.7, 12) - 0.5)
    for a, wide, out in KNOTS:
        if out < 0:
            top = top + out * bell(u - a, wide)
        else:
            foot = foot + out * bell(u - a, wide)
    d = y - 1.7 * k * arc
    dark = ease((d - top) / 0.5 + 0.5) * ease((foot - d) / 0.5 + 0.5)
    over(im, colours('gx_dust', 2.2 + 1.2 * vn(u * 5, v * 9, 1.4, 15) + 1.4 * (1 - arc) + 4.0 * (1 - dark)), 0.95 * dark * ends)


def dot(im, x, y, name, step, side, less, alpha=1.0):
    """One point of light at a pixel, with a dimmer neighbour on one axis ('h' right, 'v' below) or none."""
    for (a, b), st, al in (((x, y), step, alpha), ((x + (side == 'h'), y + (side == 'v')), step - less, alpha * 0.7)):
        if (a, b) != (x, y) or st == step:
            im[b, a] = im[b, a] * (1 - al) + colours(name, np.array(st)) * al


_STILL = {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    g = Disc(*P['disc'])
    fy = np.arange(N * FINE)[:, None] / FINE + 0 * g.u
    big = np.zeros((N * FINE, N * FINE, 3))
    big[:] = colours('gx_space', quant(np.interp(fy, [q[0] for q in P['space']], [q[1] for q in P['space']])))
    galaxy(big, g, p)
    im = np.stack([down(big[..., c]) for c in range(3)], axis=-1)
    for x, y, s, side in P['clusters']:
        up = answer((x + 0.5 - g.cx) / g.scale, p)
        dot(im, x, y, 'gx_sombrero_glow', s + 3.4 * up, side, 1.8, 0.72 + 0.28 * up)
    for x, y, s, side in P['stars']:
        dot(im, x, y, 'gx_star', s, side, 3.0)
    im = np.clip(im, 0, 255).round()
    if not art:                       # nothing changes beside the clock: there the face keeps its first frame
        if k == 0:
            _STILL['face0'] = im.copy()
        elif 'face0' not in _STILL:
            scene(False, 0)
        calm = (XX >= 10) & (XX <= 54) & (YY <= 27)
        im[calm] = _STILL['face0'][calm]
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([scene(art, k) for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'galaxy')


KEYS = [0, 12, 18, 24, 27, 33, 38, 45]


def moments():
    """Eight moments of each version at 8x, and at 1x and 2x together, and every frame at 2x."""
    folder = os.path.join(pk.DESIGNS, SLUG)
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))
        sheet = Image.new('RGB', (8 * 132, 6 * 132), (36, 36, 36))
        for k, im in enumerate(fr):
            sheet.paste(Image.fromarray(im.astype('uint8')).resize((128, 128), Image.NEAREST), (k % 8 * 132, k // 8 * 132))
        sheet.save(os.path.join(folder, f'sheet2x-{version}.png'))


def check_pairs():
    """Each pair at 4.55:1 or more on every step its SAFE table allows, and every gx_ ramp in both tables."""
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('gx_')}
    for pair, table, lit in ((TEXT, SAFE, True), (TEXT_LIGHT, SAFE_LIGHT, False)):
        for name, v in table.items():
            if v is None:
                continue
            steps = range(round(v * 10), 101) if lit else range(round(v * 10) + 1)
            low = min(pk.contrast(rgb(t), rgb(pk.shade(name, i / 10))) for t in pair for i in steps)
            assert low >= 4.55, (pair, name, low)


if __name__ == '__main__':
    check_pairs()
    stops = PLAN[False]['space']
    space = [(y, pk.shade('gx_space', float(np.interp(y, [q[0] for q in stops], [q[1] for q in stops])))) for y in range(0, 28)]
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT,
                                 skies={'space': space}, background={'gradient': [space[0][1], space[-1][1]]},
                                 keep=[pk.shade('gx_space', i / 4) for i in range(14, 20)] + [pk.shade('gx_sombrero_glow', i / 2) for i in range(4, 21)])
    moments()
    pk.finish(problems, code)
