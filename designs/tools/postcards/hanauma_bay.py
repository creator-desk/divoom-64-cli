"""hanauma-bay: Hanauma Bay, a design of the Hawaii series.

The picture. Afternoon on Oʻahu's south-east shore, seen from high on the crater's rim above the beach. Below lies
Hanauma Bay, a sunken volcanic crater the sea broke into: a round bay held by steep green walls that curve round on
both sides and open, on the far side, to the deep blue Pacific. Its water is a clear mosaic: pale turquoise over
the sand along the beach and in a sandy pool among the reef, the reef's dark brown and olive patches showing
through, blue-green deepening toward the mouth, and deep blue beyond the reef's edge, where white surf breaks across
the mouth on the outer reef. A crescent of pale sand lines the near curve, with a strip of lawn and a few palms
behind it, and the near slope of the crater falls away under us at the bottom of the panel. The walls are tuff,
layered tan and ochre where cliffs show, green with scrub above; the afternoon sun, behind us and to the right,
lights the left wall's inner face and the right wall's outer flank warm gold-green and leaves the right wall's inner
face in blue-green shade. The sky is a clean afternoon blue paling to cream at the horizon, with a few trade-wind
clouds, white with gold undersides.

Far below, in the clear water, a green sea turtle (a fixed sprite, seen from above: an oval shell, four flippers,
a head) swims over a sand channel in the reef, its shadow on the sand beside it; a few parrotfish show as flecks of
turquoise and pink; and a handful of snorkelers lie flat on the water over the reef, each a dot with a pale
snorkel fleck.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the bay in full sun, the turtle over the reef's middle. The
turtle strokes slowly to the right (three hand-drawn poses, mirrored for direction, never rotated), dips toward a
reef patch, its shadow closing in under it and the water's blue deepening over it, turns and strokes back as it
rises. A cloud's shadow, the shape of a heaped cloud, slides across the bay from left to right, deepening the
water's colours as it passes. A set of surf rolls white across the outer reef and fades, then a second, smaller
one; the snorkelers drift a pixel or two and back; each fish glints once; the light on the water shifts in slow
swells. Then everything settles to frame 0.

How it is drawn. The crater is a height field on a ground plan (`ground`): a round bay, a ring of wall with a steep
inner face, a crest and a falling outer flank, broken open on the sea side and low on the near side, where the beach
and the lawn lie. Each column is ray-marched from the panel's foot to the horizon (`render`), so the walls rise and
hide what lies behind them, and each slope is lit by its normal against the sun. The water's colour comes from where
it lies in the bay: one ramp over sand, the reef's own ramp shown through it in patches of smooth noise, the open
sea's ramp toward the mouth. The cloud's shadow, the swells of light, the glints and the surf act on these steps;
the turtle, the fish and the snorkelers are hand-drawn sprites laid on top.

The face. The clock and the date sit on the still sky. The horizon, the bay and its walls lie below row 26 and
everything that moves below row 28.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'hanauma-bay'
POSES = 32
META = {"title": "Hanauma Bay", "category": "nature",
        "description": "From the crater's rim, Hanauma Bay's reef shows through clear turquoise water while a sea "
                       "turtle swims among snorkelers far below. #hawaii #oahu #pixelart"}

pk.register_ramps({
    # the open Pacific beyond the mouth: navy, cobalt, a lit blue, a pale crest
    'hi_hanauma_sea': pk.make_ramp(['#061A50', '#0C2E7C', '#1446A0', '#2462BC', '#4886D2', '#8EBCE6', '#E8F6FF'], 13),
    # the bay's clear water over sand: deep teal, blue-green, turquoise, pale aqua
    'hi_hanauma_lagoon': pk.make_ramp(['#0A3C70', '#0E5C8E', '#1286A6', '#20AEB8', '#4CCEC4', '#8AE6D2',
                                       '#CCF6E4', '#F6FFF2'], 13),
    # the reef through clear water: deep violet-brown, umber, olive, a pale coral crown
    'hi_hanauma_reef': pk.make_ramp(['#102A3C', '#1E3A40', '#34423A', '#544630', '#765230', '#966C34',
                                     '#B48C44', '#D0B068'], 11),
    # the crater's scrub and grass in the afternoon sun: blue-green shade to warm gold-green
    'hi_hanauma_green': pk.make_ramp(['#08202E', '#0E3440', '#164C40', '#286636', '#4A8232', '#7C9C34',
                                      '#B4B24A', '#E2C872', '#FFE2A8'], 13),
    # tuff cliffs: violet shade, brown, ochre, gold
    'hi_hanauma_tuff': pk.make_ramp(['#1E2438', '#34384A', '#544A52', '#7C6054', '#A87C5C', '#D0A06A',
                                     '#F0C88A', '#FFE6B8'], 11),
})

SKY_STOPS = [(0, '#5C98DC'), (0.35, '#78ACE2'), (0.7, '#A4C6E4'), (0.9, '#CED4D8'), (1.0, '#F0DCBE')]


def sky_stops(H):
    return [(round(f * H), c) for f, c in SKY_STOPS] + [(63, '#F0DCBE')]


SAND = 'sp_sand'
FOAM = '#FBF8EE'
TURTLE = {'S': '#A68E46', 'o': '#6A5A30', 't': '#5E7258', 'f': '#A2BCA0', 'h': '#B4C8A8'}

# ---- the layout of each version: the ground is laid out in ground pixels, X across (0 under the panel's middle) and
# Z forward from the panel's foot; the bay is a circle of radius R about Z = Zc. A ground point at Z is drawn at row
# Ybot - k Z (beyond Zm the sea is pressed toward the horizon at row Yh), and a height h lifts it hk h rows.
ART = dict(Yh=12, Ybot=64.0, k=0.62, hk=0.8, Zc=37.0, R=24.0, persp=0.10, Hr=11.0,
           clouds=[(5.5, 1, 17, 3.6, 1), (9.5, 35, 57, 4.4, 2), (3.5, 54, 70, 2.8, 3)],
           turtle=(25, 35), turtle_run=6, snork=[(36, 41, 1), (22, 43, -1), (41, 33, 1), (17, 33, 1)],
           fish=[(31, 29, 'p'), (24, 32, 't'), (40, 39, 'p'), (35, 26, 't'), (18, 38, 't')],
           palms=[(-140, 7.5, 6), (-158, 8.5, 7), (174, 8.0, 5), (155, 8.5, 7), (136, 7.5, 6)],
           shadow=(-18, 82, 37.0, 1.0))
FACE = dict(Yh=27, Ybot=64.0, k=0.5, hk=0.62, Zc=37.0, R=22.0, persp=0.10, Hr=10.0,
            clouds=[(22.5, -6, 9, 3.4, 1), (24.5, 55, 72, 3.6, 2)],
            turtle=(25, 45), turtle_run=6, snork=[(37, 49, 1), (21, 50, -1), (42, 43, 1)],
            fish=[(31, 41, 'p'), (24, 43, 't'), (40, 47, 'p'), (35, 38, 't')],
            palms=[(-145, 8.0, 6), (-165, 8.5, 5), (160, 8.5, 6), (140, 8.0, 5)],
            shadow=(-18, 82, 46.5, 0.75))
for _L in (ART, FACE):
    _L['H'] = _L['Yh']
    _L['Zm'] = _L['Zc'] + _L['R'] + 8.0


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


# ---- the crater as a height field, seen from the rim

def screen_y(L, Z):
    """The row a ground point at Z lies on (before its height lifts it), and how many rows one ground pixel takes
    there: even across the bay, pressed toward the horizon beyond it."""
    k, Zm = L['k'], L['Zm']
    if Z <= Zm:
        return L['Ybot'] - k * Z, k
    ym = L['Ybot'] - k * Zm
    span = ym - L['Yh']
    e = math.exp(-k * (Z - Zm) / span)
    return L['Yh'] + span * e, k * e


def scale_x(L, Z):
    return 1.0 - L['persp'] * min(Z, 120.0) / 60.0


def ground(L, X, Z):
    """What lies at ground point (X, Z): {'h', 'land', 'e' (pixels out from the bay's edge), 'phi' (degrees from the
    mouth, 0 straight out to sea, +-180 at the beach), 'rb' (distance from the bay's centre in radii), 'A' (how much of
    the crater wall stands there), 'Nf' (how near the beach side)}."""
    R = L['R']
    dz = Z - L['Zc']
    d = math.hypot(X, dz)
    phi = math.degrees(math.atan2(X, dz))
    Re = R * (1.0 + 0.05 * (vnoise(phi * 0.12, 0, 1.0, 7) - 0.5))
    e = d - Re
    rb = d / Re
    ap = abs(phi)
    A = smoothstep((ap - 40.0) / 22.0)
    Nf = smoothstep((ap - 118.0) / 34.0)
    wc = 4.5 + 1.5 * vnoise(phi * 0.1, 5, 1.0, 12)
    out = dict(e=e, phi=phi, rb=rb, A=A, Nf=Nf, X=X, Z=Z, wc=wc)
    if e < 0:
        out.update(h=0.0, land=False)
        return out
    Hr = L['Hr'] * (0.8 + 0.4 * vnoise(phi * 0.06, 3, 1.0, 11))
    base_out = Hr * 0.6 * smoothstep((ap - 75.0) / 40.0)
    if e < wc:
        hr = Hr * (1 - (1 - e / wc) ** 2) ** 0.8
    else:
        hr = base_out + (Hr - base_out) * math.exp(-((e - wc) / (7.0 + 5.0 * smoothstep((ap - 60) / 40))) ** 2)
    hr *= 1.0 + 0.12 * (vnoise(X, Z, 3.0, 13) - 0.5)
    if e > wc:                                              # gullies and spurs down the outer flanks
        hr += 1.6 * (vnoise(phi * 0.55, (e - wc) * 0.12, 1.0, 14) - 0.5) * min(1.0, (e - wc) / 3.0)
    if e < 3.2:
        hn = 0.3
    elif e < 10.5:
        hn = 0.6
    else:
        hn = 0.6 + min(2.5, 0.3 * (e - 10.5))
    h = A * ((1 - Nf) * hr + Nf * hn)
    land = h > 0.45 or (Nf > 0.3 and A > 0.5)
    out.update(h=h if land else 0.0, land=land)
    return out


def render(L):
    """Ray-march each column from the panel's foot to the horizon: every pixel takes the nearest ground point drawn
    over it. Returns {(x, y): ground point} for every pixel below the horizon."""
    out = {}
    for x in range(N):
        ybuf = N
        Z = 0.0
        while Z < 600 and ybuf > L['Yh']:
            X = (x + 0.5 - 32.0) / scale_x(L, Z)
            g = ground(L, X, Z)
            y0, dydz = screen_y(L, Z)
            top = y0 - L['hk'] * g['h'] * (dydz / L['k'])
            yt = max(L['Yh'], int(math.floor(top + 0.5)))
            if yt < ybuf:
                for y in range(yt, ybuf):
                    out[(x, y)] = g
                ybuf = yt
            Z += 0.15 if Z < L['Zm'] + 10 else 1.0
    return out


def slope(L, g):
    X, Z = g['X'], g['Z']
    hx = (ground(L, X + 0.5, Z)['h'] - ground(L, X - 0.5, Z)['h'])
    hz = (ground(L, X, Z + 0.5)['h'] - ground(L, X, Z - 0.5)['h'])
    return hx, hz


SUN = (0.55, -0.50, 0.67)                                   # toward the sun: right, behind us, up


# ---- static fields, per version

_ST = {}


def statics(art):
    if art in _ST:
        return _ST[art]
    L = ART if art else FACE
    gp = render(L)
    land, water = {}, {}
    for q, g in gp.items():
        if g['land']:
            land[q] = g
    for q, g in gp.items():
        if not g['land']:
            water[q] = water_info(L, q[0], q[1], g)
    # drop reef specks smaller than a few pixels: lone dark dots on the sand read as eyes
    reefs = {q for q, w in water.items() if w[2] is not None}
    seen = set()
    for q in sorted(reefs):
        if q in seen:
            continue
        comp, todo = [], [q]
        seen.add(q)
        while todo:
            c = todo.pop()
            comp.append(c)
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nb = (c[0] + d[0], c[1] + d[1])
                if nb in reefs and nb not in seen:
                    seen.add(nb)
                    todo.append(nb)
        if len(comp) < 6:
            for c in comp:
                w = water[c]
                water[c] = (w[0], w[1] + 0.8, None, 0.0, w[4], w[5])
    st = dict(land=land, water=water, gp=gp)
    st['land_col'] = {q: land_colour(L, g) for q, g in land.items()}
    # a lace of white where the water meets the land: at the walls' foot and the beach, on the open sea a thin line
    st['lace'] = {}
    for (x, y), g in st['gp'].items():
        if g['land']:
            continue
        if (x, y + 1) in land or (x - 1, y) in land or (x + 1, y) in land or (x, y - 1) in land:
            st['lace'][(x, y)] = 0.5 if g['rb'] < 1.0 else 0.35
    _ST[art] = st
    return st


def water_info(L, x, y, g):
    """(ramp, step, reef step or None, reef visibility) of a water pixel, before light and shadow."""
    u, v, rb = g['X'] / L['R'], -(g['Z'] - L['Zc']) / L['R'], g['rb']
    if rb >= 1.0:
        # the open ocean: deep blue, paler toward the horizon and on the shelf just outside the mouth
        far = smoothstep((g['Z'] - L['Zm']) / 120.0)
        s = 3.2 + 1.6 * far ** 1.5 + 0.7 * (vnoise(x * 0.35, y * 2.0, 2.0, 29) - 0.5)
        shelf = max(0.0, 1.0 - (rb - 1.0) / 0.3) * (1 - g['A'])
        s += 1.6 * shelf
        return ('hi_hanauma_sea', s, None, 0.0, 0.0, 0.0)
    depth = smoothstep((0.55 - v) / 1.5)
    s = 9.4 - 6.2 * depth
    edge = 1.0 - rb
    mouth = (1 - g['A']) * smoothstep((-v - 0.35) / 0.6)    # the bay opens to the sea: its water deepens to blue
    if edge < 0.10:
        s += 1.8 * (1 - edge / 0.10) * (1 - mouth)
    reef, vis = None, 0.0
    zone = smoothstep((0.93 - rb) / 0.1) * smoothstep((v + 0.8) / 0.15) * smoothstep((0.42 - v + 0.3 * (vnoise(g['X'], 0, 3.0, 28) - 0.5)) / 0.12)
    X, Z = g['X'], g['Z']
    n = 0.62 * vnoise(X, Z, 5.0, 321) + 0.38 * vnoise(X, Z, 2.4, 322)
    pool = math.hypot((u - 0.10) / 0.26, (v - 0.32) / 0.22) + 0.25 * (vnoise(X, Z, 2.5, 25) - 0.5)
    chan = abs(u + 0.22 - 0.2 * v + 0.12 * (vnoise(0, Z, 3.0, 26) - 0.5))
    thresh = 0.42 + 0.12 * smoothstep((v - 0.1) / 0.5) + 0.3 * smoothstep((0.9 - pool) / 0.3) \
        + 0.22 * smoothstep((0.07 - chan) / 0.05)
    tx, ty = L['turtle']
    tp = math.hypot((x - tx - 6.5) / 9.5, (y - ty - 2.5) / 4.2) + 0.35 * (vnoise(x, y, 2.0, 27) - 0.5)
    thresh += 0.5 * smoothstep((1.0 - tp) / 0.25)          # the sand channel the turtle swims along
    if zone > 0.05 and n > thresh:
        m = vnoise(X, Z, 3.0, 23)
        reef = (5.4 + 1.6 * (m - 0.5) - 9.0 * min(0.25, n - thresh), vnoise(X, Z, 4.0, 24))
        vis = zone * (0.9 - 0.3 * depth)
    elif zone > 0.05 and n > thresh - 0.035:
        s += 0.8                                            # a pale sand rim round each patch
    return ('hi_hanauma_lagoon', s, reef, vis, mouth, 4.6 + 0.8 * smoothstep((rb - 0.6) / 0.4))


def land_colour(L, g):
    """A land pixel's colour: the beach and lawn on the near curve, the crater's walls lit by the sun behind us and
    to the right, tuff cliffs where the walls are steep, a bright rim along their crests."""
    e, Nf = g['e'], g['Nf']
    X, Z = g['X'], g['Z']
    if Nf > 0.5 and e < 3.2:
        s = 8.2 + 1.0 * (vnoise(X, Z, 2.0, 31) - 0.5) - (1.6 if e < 0.6 else 0.0)
        return shade(SAND, s)
    hx, hz = slope(L, g)
    n = (-hx, -hz, 1.0)
    nl = math.sqrt(sum(c * c for c in n))
    sl = math.sqrt(sum(c * c for c in SUN))
    lit = sum(a * b for a, b in zip(n, SUN)) / nl / sl      # 0.67 on flat ground
    steep = math.hypot(hx, hz)
    if Nf > 0.5 and e < 10.5:
        s = 7.6 + 0.8 * (vnoise(X, Z, 2.0, 32) - 0.5)
        if vnoise(X, Z, 2.2, 39) > 0.66 and e > 4.5:
            s -= 2.6                                        # clumps of low trees in the park
        return shade('hi_hanauma_green', s)
    s = 2.8 + 6.0 * lit + 0.5 * (vnoise(X, Z, 2.6, 37) - 0.5)
    rim = abs(e - g['wc']) < 0.8 and g['A'] > 0.6 and Nf < 0.6
    if steep > 1.25 + 0.4 * vnoise(X, Z, 3.0, 35) and Nf < 0.6:
        bands = math.sin(g['h'] * 2.4 + 1.6 * vnoise(X, Z, 3.0, 34))
        ts = 3.6 + 4.6 * lit + 0.6 * bands
        c = shade('hi_hanauma_tuff', max(0.0, ts))
        if vnoise(X, Z, 2.0, 36) > 0.64:
            c = mix(c, shade('hi_hanauma_green', s - 0.6), 0.65)
        return c
    s -= 1.6 * smoothstep((vnoise(X, Z, 2.6, 38) - 0.66) / 0.08)     # dark clumps of scrub
    if rim:
        s = max(s, 7.0) + 1.6
    c = shade('hi_hanauma_green', max(0.0, min(12.0, s)))
    return mix(c, '#FFD48A', 0.16 * smoothstep((lit - 0.6) / 0.3))      # the afternoon's gold on the sunlit slopes


# ---- sky and clouds (still)

def clouds(f, L, art):
    """Trade-wind clouds: round white heads on a flat foot, lilac-grey shade low on them, gold along the underside."""
    for cy, x0, x1, thick, seed in L['clouds']:
        w = x1 - x0
        heads = [(x0 + w * (0.12 + 0.76 * i / 4.0) + 1.2 * (noise(i, seed, 41) - 0.5),
                  thick * (0.45 + 0.35 * noise(i, seed, 42)) * (0.8 + 0.9 * math.sin(math.pi * i / 4.0)))
                 for i in range(5)]
        for x in range(max(0, x0 - 1), min(N, x1 + 2)):
            if not art and 10 <= x <= 54:
                continue
            top = 0.0
            for hx, r in heads:
                dd = (x + 0.5 - hx) / (1.1 * r + 0.8)
                if abs(dd) < 1:
                    top = max(top, r * math.sqrt(1 - dd * dd))
            if top < 0.5:
                continue
            for y in range(int(math.floor(cy - top)), int(math.floor(cy)) + 1):
                up = cy - (y + 0.5)
                if not (0 <= y < L['H']) or up > top + 0.2 or up < -0.5:
                    continue
                if up < 0.5:
                    c = '#F8D49A'
                elif up < 1.4:
                    c = '#DCD6E2'
                else:
                    c = '#FFFCF4'
                f[(x, y)] = c


# ---- motion: poses

def shadow_at(L, x, y, P):
    """The cloud's shadow over the bay, 0..1: three rounds joined by a smooth maximum, slid left to right over poses
    2-30 by whole pixels, flattened by the view."""
    x0, x1, sy, sc = L['shadow']
    if P < 2 or P > 30:
        return 0.0
    ox = int(round(x0 + (x1 - x0) * (P - 2) / 28.0))
    acc = 0.0
    for dx, dy, rr in ((-7, 1.5, 7.0), (0, -1.0, 9.0), (8, 1.0, 6.5)):
        d = math.hypot((x + 0.5 - ox - dx * sc) / (rr * sc), (y + 0.5 - sy - dy * sc) / (rr * sc * 0.62))
        acc += math.exp(-3.0 * d * d) * 1.0
    return smoothstep((acc - 0.25) / 0.45)


def swell_light(x, y, t):
    """Slow swells of light on the water: one soft band passing each pixel once a loop."""
    return 0.45 * math.sin(2 * math.pi * (t - 0.035 * x - 0.06 * y))


def surf(L, x, y, P, st):
    """White surf on the outer reef across the mouth, in broken lengths: a set rolls in over poses 3-6, holds and
    fades by 14; a smaller one at 18, faded by 28. A pixel whitens as the crest reaches it, stays white behind it,
    and fades with the rest, so none flickers."""
    g = st['gp'].get((x, y))
    if g is None or g['land']:
        return 0.0
    rb, phi = g['rb'], g['phi']
    if abs(phi) > 44 or rb < 0.97 or rb > 1.2:
        return 0.0
    out = 0.0
    for start, amp, seed in ((3, 1.0, 63), (18, 0.75, 64)):
        if vnoise(phi * 0.12, 0, 1.0, seed) < 0.36:
            continue                                        # gaps between the lengths of surf
        reef = 1.04 + 0.09 * (vnoise(phi * 0.18, 1, 1.0, 65) - 0.5)
        tex = 0.7 + 0.3 * vnoise(g['X'], g['Z'], 1.6, seed + 5)
        back = 0.02 + 0.05 * vnoise(phi * 0.4, 2, 1.0, 66)

        def white(q):
            if q < 0:
                return 0.0
            crest = reef + 0.09 * (1 - smoothstep(q / 3.0))
            if rb < crest - 0.025 or rb > reef + 0.1:
                return 0.0
            a = smoothstep((rb - (crest - 0.025)) / 0.03)
            a *= 1.0 - 0.6 * smoothstep((rb - crest - back) / 0.04)        # thinner foam behind the crest
            return a * amp * smoothstep((q + 1) / 3.0) * (1.0 - smoothstep((q - 4) / 6.0)) * tex
        q = P - start
        out = max(out, 0.55 * white(q) + 0.45 * white(q - 1))          # each pixel whitens over two poses
    return out


# ---- the turtle, the fish, the snorkelers

TURTLE_POSES = {
    'glide': ["..ff...",
              ".oSSo..",
              "tSSSSoh",
              ".oSSo..",
              "..ff..."],
    'reach': ["....ff.",
              ".oSSo..",
              "tSSSSoh",
              ".oSSo..",
              "....ff."],
    'pull': ["...ff..",
             ".oSSo..",
             "tSSSSoh",
             ".oSSo..",
             "...ff.."],
}
STROKES = ['glide', 'reach', 'pull']


def turtle_state(L, P):
    """The turtle's corner, its facing (+1 right, -1 left), its pose and how deep it is (0 near the top of the water,
    1 down at the reef). Out to the right over poses 1-13, a dip over 11-19, the turn at 16, and back by 30."""
    x0, y0 = L['turtle']
    run = L['turtle_run']
    if P <= 15:
        o = min(1.0, max(0.0, (P - 1) / 12.0))
        face = 1
    else:
        o = 1.0 - min(1.0, max(0.0, (P - 17) / 12.0))
        face = -1 if P < 30 else 1
    dx = int(round(run * o))
    dip = smoothstep((P - 10) / 4.0) * (1 - smoothstep((P - 18) / 5.0))
    dy = 1 if dip > 0.5 else 0
    moving = (1 <= P <= 13) or (17 <= P <= 29)
    st = STROKES[1 + (P // 2) % 2] if moving else 'glide'
    return x0 + dx, y0 + dy, face, st, dip


def turtle(f, L, P, st):
    x, y, face, name, dip = turtle_state(L, P)
    rows = TURTLE_POSES[name]
    if face < 0:
        rows = [r[::-1] for r in rows]
    # its shadow on the sand, down and to the right, closing in as it dips
    off = 2 if dip < 0.5 else 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in 'So':
                q = (x + i + off, y + j + off)
                if q in st['water'] and q in f:
                    f[q] = mix(f[q], '#0C4A6E', 0.38 - 0.1 * dip)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in TURTLE:
                q = (x + i, y + j)
                if q in f and q in st['water']:
                    f[q] = mix(TURTLE[ch], f[q], 0.06 + 0.24 * dip)


FISH = {'p': ('#E878A4', '#FFC8DA'), 't': ('#30C8C0', '#C8FFF4')}


def fish(f, L, P, st):
    """Parrotfish: two-pixel flecks of pink or turquoise, each glinting once at its own pose and drifting a pixel."""
    for n, (x, y, kind) in enumerate(L['fish']):
        base, hi = FISH[kind]
        g = pk.bump((P - 4 - 6 * n) / POSES, 0.22)
        dx = 1 if 8 + 3 * n <= P < 22 + 2 * n else 0
        for i, a in ((0, 0.72), (1, 0.5)):
            q = (x + dx + i, y)
            if q in st['water'] and q in f:
                c = mix(base, hi, g)
                f[q] = mix(f[q], c, min(1.0, a + 0.3 * g))


SNORKEL = {'k': '#5A3A30', 'b': None, 'w': '#F4F8F0'}
SUITS = ['#F05A4A', '#FFC848', '#3A4AA8', '#F08AB4']


def snorkelers(f, L, P, st):
    """Snorkelers lying flat: a head, a body in a bright suit, a pale snorkel fleck above the head. Each drifts a
    pixel or two and back at its own time."""
    for n, (x, y, d) in enumerate(L['snork']):
        drift = int(round(2 * min(smoothstep((P - 3 - 2 * n) / 6.0), 1 - smoothstep((P - 18 - n) / 8.0))))
        x1 = x + d * drift
        head, body = (x1, y), (x1 + d, y)
        put = [(head, '#5A3428'), (body, SUITS[n % len(SUITS)]), ((x1, y - 1), '#F4F8EE'),
               ((x1 + 2 * d, y), '#24485C')]
        for q, c in put:
            if q in st['water'] and q in f:
                f[q] = mix(f[q], c, 0.55 if q == (x1 + 2 * d, y) else 1.0)


# ---- palms

PALM = [".g.....g.",
        "..gG.Gg..",
        "gGGGdGGGg",
        "g.GdtdG.g",
        "...gtg...",
        "....t....",
        "....t...."]
PALM_LEG = {'g': '#1C4A36', 'G': '#3E7A3A', 'd': '#10302A', 't': '#9A7656'}


def palm_spots(L):
    """Where the palms stand on the lawn behind the beach: ground angles and how far back, to panel places."""
    out = []
    for phi, e, h in L['palms']:
        Re = L['R'] * (1.0 + 0.05 * (vnoise(phi * 0.12, 0, 1.0, 7) - 0.5))
        d = Re + e
        X = d * math.sin(math.radians(phi))
        Z = L['Zc'] + d * math.cos(math.radians(phi))
        y0, dydz = screen_y(L, Z)
        g = ground(L, X, Z)
        out.append((int(round(32 + X * scale_x(L, Z))), int(round(y0 - L['hk'] * g['h'])), h))
    return out


def palms(f, L):
    for (x, y, h) in palm_spots(L):
        rows = PALM[:h]
        top = y - len(rows) + 1
        # the crown's shadow on the lawn, down and to the left
        for j in range(3):
            for i, ch in enumerate(rows[j]):
                if ch in 'gG':
                    q = (x - 4 + i - 2, top + j + len(rows) - 1)
                    if q in f:
                        f[q] = mix(f[q], '#10303A', 0.3)
        pk.sprite(f, x - 4, top, rows, PALM_LEG)


# ---- composing

def sky_colour(L, x, y):
    return pk.stops_colour(sky_stops(L['H']), y)


_BACK = {}


def backdrop(art):
    if art not in _BACK:
        L = ART if art else FACE
        f = {(x, y): sky_colour(L, x, y) for y in range(N) for x in range(N)}
        clouds(f, L, art)
        _BACK[art] = f
    return _BACK[art]


def water_colour(L, x, y, info, t, sh):
    ramp, s, reef, vis, mouth, sea_s = info
    sw = swell_light(x, y, t)
    s = s + sw * (0.6 if ramp == 'hi_hanauma_sea' else 1.0)
    s -= 2.2 * sh
    c = shade(ramp, max(0.0, round(s * 3) / 3))
    if mouth > 0:
        c = mix(c, shade('hi_hanauma_sea', max(0.0, round((sea_s + 0.6 * sw - 1.6 * sh) * 3) / 3)), mouth)
    if reef is not None:
        rs, hue = reef
        rc = shade('hi_hanauma_reef', max(0.0, rs - 1.4 * sh))
        if hue > 0.62:
            rc = mix(rc, '#4A7A5A', 0.45 * smoothstep((hue - 0.62) / 0.15))     # olive-green coral heads
        elif hue < 0.3:
            rc = mix(rc, '#2A3A6A', 0.4 * smoothstep((0.3 - hue) / 0.15))       # deeper, bluer patches
        c = mix(c, rc, vis)
    if sh > 0:
        c = mix(c, '#0A3A8C', 0.18 * sh)                    # deeper, bluer under the shadow
    return c


def glints(L, x, y, P, st):
    """A few still specks of sun on the water, each brightening once a loop at its own time."""
    if noise(x, y, 71) < 0.985:
        return 0.0
    return pk.bump(P / POSES - noise(x, y, 72), 0.25)


def frame(k, art):
    L = ART if art else FACE
    st = statics(art)
    P = pose(k)
    t = P / POSES
    f = dict(backdrop(art))
    for q, c in st['land_col'].items():
        sh = shadow_at(L, *q, P)
        f[q] = mix(c, '#14285A', 0.32 * sh) if sh > 0 else c
    for (x, y), info in st['water'].items():
        sh = shadow_at(L, x, y, P)
        c = water_colour(L, x, y, info, t, sh)
        if (x, y) in st['lace']:
            c = mix(c, FOAM, st['lace'][(x, y)])
        a = surf(L, x, y, P, st)
        if a > 0.04:
            c = mix(c, FOAM, min(1.0, a))
        g = glints(L, x, y, P, st)
        if g > 0.05:
            c = mix(c, '#FFF4D0', 0.75 * g)
        f[(x, y)] = c
    palms(f, L)
    fish(f, L, P, st)
    snorkelers(f, L, P, st)
    turtle(f, L, P, st)
    if not art and k:                                      # beside the clock, nothing changes
        f0 = frame(0, False)
        for q in list(f):
            if pk.near_calm(*q):
                f[q] = f0[q]
    return f


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'bay')


KEYS = [0, 6, 13, 19, 25, 31, 37, 43]


def moments():
    """Eight moments of each version, at 8x, and at 1x and 2x together."""
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        folder = os.path.join(pk.DESIGNS, SLUG)
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))


def poses_sheet():
    """Every turtle pose at 2x on the whole panel, with the turtle and its neighbours at 8x beneath: zoom-poses.png."""
    folder = os.path.join(pk.DESIGNS, SLUG)
    picks = [(0, 'rest'), (2, 'reach'), (4, 'pull'), (12, 'dip'), (16, 'turn'), (22, 'back'), (24, 'back pull'),
             (30, 'home')]
    fr = pk._frames(SLUG, 'art')
    sheet = Image.new('RGB', (len(picks) * 136 + 8, 128 + 24 + 14 * 8 + 16), (30, 30, 30))
    for i, (P, name) in enumerate(picks):
        k = [k for k in range(48) if pose(k) == P][0]
        im = Image.fromarray(fr[k].astype('uint8'))
        sheet.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 16))
        pk._label(sheet, f'{k}: {name}', 8 + i * 136, 2)
        x0, y0 = ART['turtle']
        crop = im.crop((x0 - 4, y0 - 4, x0 + 12, y0 + 10))
        sheet.paste(crop.resize((crop.width * 8, crop.height * 8), Image.NEAREST), (8 + i * 136, 152))
    sheet.save(os.path.join(folder, 'zoom-poses.png'))


KEEP = [pk.stops_colour(sky_stops(FACE['H']), y) for y in range(28)]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS[:4]
        sheet = Image.new('RGB', (len(ks) * 520, 520 * 2 + 220), (30, 30, 30))
        for col, k in enumerate(ks):
            for row, art in enumerate((True, False)):
                im = Image.new('RGB', (N, N))
                for p, c in frame(k, art).items():
                    im.putpixel(p, tuple(int(v) for v in pk.rgb(c)))
                sheet.paste(im.resize((512, 512), Image.NEAREST), (col * 520, row * 520))
                sheet.paste(im, (col * 520 + row * 200, 1050))
                sheet.paste(im.resize((128, 128), Image.NEAREST), (col * 520 + row * 200 + 66, 1050))
        sheet.save(os.path.join(pk.DESIGNS, SLUG, 'quick.png'))
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, skies={'afternoon': sky_stops(FACE['H'])}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    poses_sheet()
    pk.finish(problems, code)
