"""Andromeda: the great spiral galaxy as a long tilted disc on a slant, golden at its core, cut by dark dust, blue and ragged at its ends, with its two small companions beside it. Opener of the Galaxies and Nebulae series.

The picture: the disc is tipped about 77 degrees from face on, so it is a long narrow slant that leaves the panel at the upper right and frays out at the lower left. The middle is old stars: a soft gold glow, brightest at a small cream heart, that stands a little out of the disc above and below and goes to rose brown outward. The lower edge is the side nearer to us: there the dust lies in front of the light, as broken dark arcs with thin lit bands between. The far side shows only one faint arc. Outside them wind two tight arms of young blue stars, broken into patches of unlike size, with a few pink clouds of glowing hydrogen and one large blue star cloud at the left (NGC 206). The disc's edge is ragged and ends in patches. M32 is the small round bright companion close over the upper edge; M110 is the larger, fainter oval that stands clear below. Space is plain deep violet with a few unlike stars.

The story, one a loop: stillness; then a slow swell of light leaves the core and travels out along the disc, the arms and star clouds brightening as it passes and settling behind it; it fades at the ends, and all is still again. The galaxy does not turn.

Facts: M32 lies 24 arcminutes south of the centre and M110 25 north and 27 west; turned into the disc's own axes that is 19 along and 15 across on the far side, and 3 along and 36 across on the near side, and they are drawn at those places and at their true sizes, on the scale of the disc. The whole sky is turned, never mirrored, so the arms wind the right way: the galaxy turns anticlockwise seen from here, and its arms trail. The near side is the north-west one, here the lower edge. Bent: the lanes and arms are fewer and wider than the real ones, the colours stronger than the eye sees, the pink clouds far larger than life; light does cross the disc, but in a hundred thousand years, and no such wave is seen.

For the series: TEXT_LIGHT (for dark space) and TEXT (for a bright field such as a wall of glowing gas), and the shared gx_ ramps: gx_space, gx_star, gx_gold (cores), gx_arm (young blue stars), gx_rose and gx_teal (glowing hydrogen and oxygen) and gx_dust. SAFE and SAFE_LIGHT hold the steps that may lie behind each pair. Helpers: beat, vn, ease, colours, quant, over, bell, Disc (a tilted disc's own coordinates), galaxy, swell, oval, down.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'andromeda-galaxy'
FRAMES, SPEED = 48, 200
META = {"title": "Andromeda", "category": "nature",
        "description": "The Andromeda Galaxy, a long tilted disc with a golden core, dark dust lanes and blue outer arms, its two small companions beside it, as a slow swell of light travels outward. #galaxy #space #pixelart"}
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
})
GX = ('gx_space', 'gx_star', 'gx_gold', 'gx_arm', 'gx_rose', 'gx_teal', 'gx_dust')
# the lowest step of each ramp that may lie behind TEXT, and the highest that may lie behind TEXT_LIGHT, at 4.55:1 or better (None: no step may)
SAFE = {'gx_space': None, 'gx_star': 4.6, 'gx_gold': 4.9, 'gx_arm': 5.2, 'gx_rose': 5.6, 'gx_teal': 4.9, 'gx_dust': 8.9}
SAFE_LIGHT = {'gx_space': 8.3, 'gx_star': 2.5, 'gx_gold': 2.7, 'gx_arm': 3.0, 'gx_rose': 3.3, 'gx_teal': 2.8, 'gx_dust': 6.8}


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


# ---- the tilted disc

TILT = math.radians(77.0)             # from face on
FINE = 3                              # each pixel is the mean of FINE x FINE samples


class Disc:
    """A spiral galaxy's disc seen at a tilt. (cx, cy): its centre in pixels; slant: the long axis' angle above level, in degrees; scale: pixels to an arcminute. For every sample: u, v, the place on the sky along the long axis (towards the galaxy's north-east end, right on the panel) and the short one (towards the near side, down), and r, th, the place in the disc's own plane, all in arcminutes, so that everything drawn in the plane foreshortens by itself."""

    def __init__(self, cx, cy, slant, scale):
        o = (np.arange(N * FINE) + 0.5) / FINE
        x, y = np.meshgrid(o - cx, o - cy)
        a = math.radians(slant)
        self.a, self.cx, self.cy, self.scale = a, cx, cy, scale
        self.u = (x * math.cos(a) - y * math.sin(a)) / scale
        self.v = (x * math.sin(a) + y * math.cos(a)) / scale
        self.w = self.v / math.cos(TILT)
        self.r = np.hypot(self.u, self.w)
        self.th = np.arctan2(self.w, self.u)

    def spot(self, u, v):
        """The panel point of the sky place (u, v)."""
        c, s = math.cos(self.a), math.sin(self.a)
        return self.cx + self.scale * (u * c + v * s), self.cy + self.scale * (v * c - u * s)


def down(a):
    """Samples to pixels: the mean of each FINE x FINE block."""
    return a.reshape(N, FINE, N, FINE).mean(axis=(1, 3))


def clean(a, low=0.09):
    """Cut the faint tail off an alpha, so that a glow ends on plain space and leaves no blotches there."""
    return np.clip((np.asarray(a) - low) / (1 - low), 0, 1)


def bell(x, w):
    return np.exp(-(x / w) ** 2)


# Dust lanes as arcs in the disc's own plane: (radius at the near side in arcminutes, drift of the radius per radian of th, from th, to th, half width, depth, seed). th runs from 0 at the right end through the near side (pi/2) to pi at the left end; it is negative on the far side.
LANES = ((23.0, 5.0, 0.35, 2.95, 4.2, 1.0, 1),
         (43.0, 9.0, 0.35, 1.75, 4.6, 1.0, 2),
         (41.0, 6.0, 2.00, 2.80, 4.4, 0.85, 3),
         (66.0, 6.0, 0.95, 2.20, 5.0, 0.7, 4),
         (31.0, -3.0, -2.75, -0.75, 3.4, 0.45, 5))

# Star clouds in the disc's plane: (u, v on the sky in arcminutes, size in pixels, strength), pink with young hydrogen
PINK = ((52.0, 3.6, 0.82, 1.0), (-37.0, 7.4, 0.7, 0.9), (68.0, -1.4, 0.62, 0.9), (-61.0, 3.4, 0.85, 1.0), (25.0, 9.6, 0.5, 0.8), (-52.0, -3.6, 0.5, 0.75), (36.0, -6.8, 0.45, 0.6))
# blue ones: the first is the great star cloud at the south-west end (NGC 206)
BLUE = ((-41.0, 0.2, 1.1, 1.0), (60.0, -3.4, 0.7, 0.8), (43.0, 6.6, 0.6, 0.7), (-54.0, 1.4, 1.2, 0.75), (-22.0, 9.4, 0.6, 0.6), (80.0, 2.0, 0.7, 0.7), (-68.0, 1.0, 0.9, 0.6))

# The companions' true places on the sky from the galaxy's centre, in arcminutes along (u, v)
M32, M110 = (-19.4, -14.5), (3.3, 36.3)

PLAN = {
    True: dict(disc=(41.0, 25.5, 35.0, 0.60), space=[(0, 3.5), (63, 4.7)],
               stars=((7, 9, 8.6, 'v'), (25, 4, 4.4, ''), (14, 21, 3.6, ''), (36, 60, 5.0, ''), (46, 53, 3.4, ''), (3, 32, 5.6, ''), (23, 55, 7.2, 'h'), (60, 57, 4.2, ''))),
    False: dict(disc=(33.0, 44.0, 23.0, 0.50), space=[(0, 3.5), (63, 4.7)],
                stars=((4, 9, 7.6, 'v'), (60, 16, 4.6, ''), (7, 30, 4.0, ''), (15, 60, 5.6, 'h'), (59, 55, 4.2, ''))),
}


def wave_at(p):
    """The swell of light: how far out it has travelled, in arcminutes, and how strong it is, 0..1. Quiet, out from the core over poses 5 to 25, gone, quiet."""
    return float(np.interp(p, [5, 26], [0, 104])), float(np.interp(p, [0, 5, 9, 19, 26, 32], [0, 0, 1, 1, 0, 0]))


def swell(r, p):
    """The lift of the swell at the radius r: a wide soft crest, longer behind than ahead."""
    at, strong = wave_at(p)
    d = r - at
    return strong * np.where(d > 0, bell(d, 14.0), bell(d, 26.0))


def galaxy(im, g, p):
    """Lay the galaxy over im (fine samples, float RGB) at pose p."""
    r, th, u, v, w = g.r, g.th, g.u, g.v, g.w
    lift = swell(r, p)
    # two trailing arms, wound tight, broken into unlike patches
    phase = 2 * th - 2 * np.log(np.maximum(r, 4) / 47.0) / math.tan(math.radians(9.5)) - math.pi
    arm = (0.5 + 0.5 * np.cos(phase + 1.6 * (vn(u, w, 26.0, 2) - 0.5))) ** 1.4
    patch = np.clip(1.9 * (0.6 * vn(u, w, 15.0, 3) + 0.4 * vn(u, w, 7.0, 8)) - 0.45, 0, 1.2)
    # the ragged outline: the disc ends at unlike distances and in patches
    end = 84.0 + 34.0 * (vn(u, w, 24.0, 5) - 0.5) + 6 * np.cos(th)
    body = ease((end - r) / 26.0)
    old = np.exp(-r / 30.0)
    bulge = np.exp(-(np.hypot(u * 0.95 - 0.15 * v, v * 1.28) / 9.0) ** 1.1)
    # the disc's faint smooth light, blue outside, rose brown inside
    warm = ease((52.0 + 22.0 * (vn(u, w, 17.0, 14) - 0.5) - r) / 44.0)
    near = 0.72 + 0.28 * np.sin(th)
    blue_step = 2.0 + 2.2 * body * patch + 4.4 * near * arm * (0.25 + 0.75 * patch) * ease((r - 24) / 26.0) + 3.8 * lift * (0.3 + 0.7 * arm * patch)
    gold_step = 2.0 + 2.2 * old + 2.3 * (patch - 0.35) * warm + 5.8 * bulge + 3.2 * lift * (0.35 + 0.65 * patch)
    cover = body * np.clip(0.30 + 0.35 * patch + 0.45 * arm + 0.6 * warm + 0.45 * lift, 0, 1)
    tone = colours('gx_arm', blue_step) * (1 - warm[..., None]) + colours('gx_gold', gold_step) * warm[..., None]
    over(im, tone, clean(cover, 0.05))
    # the core's glow stands out of the disc on both sides
    over(im, colours('gx_gold', 3.4 + 6.6 * bulge), clean(1.7 * bulge))
    # dust: dark and sharp on the near side, thin on the far side, in broken lengths
    for r0, drift, t0, t1, half, depth, seed in LANES:
        mid = math.pi / 2 if t0 > -1 else -math.pi / 2
        t = np.where((th < -1.5) & (t1 > math.pi), th + 2 * math.pi, th)
        way = r0 + drift * (t - mid) + 5.0 * (vn(t * 9.0, 0 * t, 3.0, seed) - 0.5)
        on = ease((t - t0) / 0.22) * ease((t1 - t) / 0.22)
        gaps = np.clip(3.0 * vn(t * 11.0, 0 * t + 5, 3.4, seed + 20) - 0.2, 0.15, 1)
        dark = depth * on * gaps * bell(r - way, half)
        over(im, colours('gx_dust', 1.0 + 2.6 * bell(r, 24.0) + 0.8 * lift), np.clip(1.35 * dark * np.clip(2.6 * cover - 0.25, 0, 1), 0, 0.95))
    # star clouds
    for spots, ramp, base in ((BLUE, 'gx_arm', 7.2), (PINK, 'gx_rose', 5.6)):
        for a, b, size, strong in spots:
            x, y = (u - a) * g.scale, (v - b) * g.scale
            d = np.hypot(x, y * 1.5)
            far = math.hypot(a, b / math.cos(TILT))
            up = float(swell(np.array(far), p))
            over(im, colours(ramp, np.full(r.shape, base - 3.5 * (1 - strong) + (3.2 if ramp == 'gx_rose' else 1.9) * up)), min(1.0, 0.35 + 0.65 * strong) * np.clip(1.15 - (d / (size * (1.95 + 0.6 * up))) ** 2, 0, 1) * (0.78 + 0.22 * up))


def oval(im, g, at, long, short, turn, peak, foot, alpha, soft):
    """A small elliptical galaxy at (u, v): half axes in arcminutes, its long axis turned by `turn` degrees from the great disc's."""
    a = math.radians(turn)
    x, y = g.u - at[0], g.v - at[1]
    q = np.hypot((x * math.cos(a) + y * math.sin(a)) / long, (y * math.cos(a) - x * math.sin(a)) / short)
    light = np.exp(-(q * 1.5) ** soft)
    over(im, colours('gx_gold', foot + (peak - foot) * light), clean(alpha * light))


_STILL = {}


def scene(art, k=0):
    """One frame as float RGB."""
    P, p = PLAN[art], beat(k)
    g = Disc(*P['disc'])
    fy = np.arange(N * FINE)[:, None] / FINE + 0 * g.u
    big = np.zeros((N * FINE, N * FINE, 3))
    big[:] = colours('gx_space', quant(np.interp(fy, [q[0] for q in P['space']], [q[1] for q in P['space']])))
    galaxy(big, g, p)
    oval(big, g, M110, 10.5, 5.2, 48.0, 9.0, 7.6, 0.66, 1.35)
    oval(big, g, M32, 4.4, 3.8, 20.0, 9.0, 4.5, 1.6, 1.9)
    im = np.stack([down(big[..., c]) for c in range(3)], axis=-1)
    for i, (x, y, s, side) in enumerate(P['stars']):
        im[y, x] = colours('gx_star', np.array(s))
        if side:
            q = (y, x + 1) if side == 'h' else (y + 1, x)
            im[q] = colours('gx_star', np.array(s - 3.0))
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
                                 keep=[pk.shade('gx_space', i / 4) for i in range(14, 20)] + [pk.shade('gx_arm', i / 2) for i in range(8, 21)])
    moments()
    pk.finish(problems, code)
