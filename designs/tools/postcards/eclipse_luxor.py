"""eclipse-luxor: Eclipse over Luxor, a design of Days to Mark for 2027-08-02, drawn with the Summer Postcards kit.

The day. On 2027-08-02 the Moon's shadow crosses North Africa, and at Luxor the Sun is wholly covered for more than six
minutes: the longest total eclipse over land until 2114. A picture of the moment itself, of a real place drawn from its
general shapes: no copy of one temple's columns, no carved figure, sign or lettering, no god, no tourist brand.

The picture. Midday turned to twilight. The sky is a deep dusk blue with stars and a bright planet out, and all round
the horizon burns the orange-gold glow of a total eclipse, a sunset on every side. High up hangs the eclipse: the black
disc of the Moon over the Sun, ringed by a soft pearly corona that spreads in uneven wispy streamers, with a thin rosy
rim at one edge. On the left stands a row of great sandstone columns, each a bundle of stems with abstract tie bands and
a closed papyrus-bud capital under a small abacus, carrying a heavy lintel whose right end is broken off. Behind them
and to the right runs the Nile, gold with the horizon's glow, and on the far bank date palms and the low flat-topped
desert hills stand dark against it. A felucca with a white lateen sail rides on the river. On the temple's steps a few
small people look up, one pointing; and by the columns a donkey has decided it is night.

The loop, 48 frames at 200 ms (9.6 s), is the moment held around totality, told in 32 ticks on one shared beat: of
every three frames two may change and the third holds (`beat`). Frame 0 is totality: the black disc, the corona, the
stars, the horizon glow, the donkey asleep, the people with their glasses off. The corona's streamers shimmer slowly,
each rising and falling once a loop. Then the diamond ring swells softly at the rosy edge; the sky lightens a step or
two from the horizon up, the stars fade, the people put their eclipse glasses back on one after another, and the
donkey wakes, gets up and stands looking about, puzzled. Then the light sinks into totality again: the ring fades, the
stars come back, the glasses come off, the donkey lies down and goes back to sleep, and the corona is where it began.
The donkey moves on even ticks and the people on odd ones, so no two of them change on the same frame.

The face. The clock and the date sit on the still dark sky of totality, which is the same in every frame: nothing at
x 10-54 above row 28 changes, and the lightening fades in below row 28. The eclipse hangs low on the right, just
under the date, with the lintel's top at row 28 on the left; the river, the felucca, the people and the donkey lie
below. The art version raises the eclipse high and large over the columns, with a wider corona and more stars.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise, near_calm, stops_colour  # noqa: E402

SLUG = 'eclipse-luxor'
FRAMES = pk.FRAMES
TICKS = 32
META = {"title": "Eclipse over Luxor", "category": "holiday",
        "description": "The Moon covers the Sun above great sandstone columns by the Nile at Luxor: the corona "
                       "flares, stars come out at midday, and a donkey decides it is night. #eclipse #luxor #pixelart"}

# The light clock pair: pale ice for the clock, warm gold for the date, on the dark sky of totality.
TEXT = ('#F2F7FF', '#FFD88A')

pk.register_ramps({name: pk.make_ramp(keys) for name, keys in {
    # sandstone in eclipse light: plum-brown in the dark, glowing apricot where the horizon's light reaches it
    'dm_eclipse_sandstone': ['#170E22', '#341E32', '#5C3440', '#8C5249', '#B8784F', '#DCA468', '#F6D49A'],
    # the temple floor and steps, a little greyer and cooler than the columns
    'dm_eclipse_floor': ['#120E20', '#2A2236', '#4A3A48', '#72584E', '#9C7A60', '#C8A47A', '#EED2A2'],
}.items()})
STONE, FLOOR = 'dm_eclipse_sandstone', 'dm_eclipse_floor'


def beat(k):
    """The shared beat: frame k's tick, 0 to 31, which changes on two frames of three and holds on the third."""
    return k // 3 * 2 + min(k % 3, 1)


# ---- the story, in ticks

def ramp_between(t, a, b):
    return smoothstep((t - a) / (b - a))


def light(t):
    """How far the sky has lightened out of totality, 0..1: a slow swell from the horizon, then back."""
    return min(ramp_between(t, 9, 16), 1 - ramp_between(t, 18, 25))


def ring(t):
    """The diamond ring's strength, 0..1: it swells softly, holds a moment and fades."""
    return min(ramp_between(t, 6, 12), 1 - ramp_between(t, 15, 21))


# ---- where things are, for each version

class Place:
    def __init__(self, art):
        self.art = art
        if art:
            self.hor = 42                       # the far bank's waterline
            self.ecl = (44.0, 15.0, 8.0)        # the eclipse: centre and the Moon's radius
            self.corona = 1.0
            self.lintel = (19, 25, -1, 37)      # rows y0..y1, columns x0..x1
            self.cols = [5, 18, 31]             # the columns' centres
            self.colw = 3.4                       # half the shaft's width
            self.cap = 26                       # the abacus's top row
            self.foot = 52                      # the row the columns stand on
            self.steps = [52, 56, 60]           # the top rows of the terrace's steps
            self.boat = (45.0, 45.5)            # the felucca's bow at the waterline
            self.boat_scale = 1.0
            self.people = [(38, 56, 'point'), (44, 56, 'look'), (49, 60, 'child'), (55, 56, 'look2')]
            self.donkey = (3, 60)
            self.stars = [(4, 4, 0.9), (13, 2, 0.55), (24, 7, 0.7), (30, 2, 0.45), (60, 4, 0.6), (35, 11, 0.4),
                          (8, 13, 0.5), (59, 25, 0.45), (21, 14, 0.35), (52, 2, 0.4), (62, 15, 0.5)]
            self.planet = (27, 11)
            self.hills = [(33, 40.6), (38, 39.4), (42, 38.6), (44, 37.0), (46, 38.4), (52, 38.8), (58, 39.2), (64, 39.6)]
            self.palms = [(34, 41, 7), (37, 41, 9), (61, 41, 8)]
        else:
            self.hor = 46
            self.ecl = (46.0, 35.5, 5.2)
            self.corona = 0.72
            self.lintel = (28, 32, -1, 31)
            self.cols = [4, 15, 26]
            self.colw = 2.6
            self.cap = 33
            self.foot = 54
            self.steps = [54, 58, 61]
            self.boat = (53.0, 50.0)
            self.boat_scale = 0.8
            self.people = [(33, 58, 'point'), (38, 58, 'look'), (43, 61, 'child'), (48, 58, 'look2')]
            self.donkey = (1, 62)
            self.stars = [(3, 3, 0.8), (7, 12, 0.55), (58, 4, 0.7), (61, 14, 0.5), (56, 22, 0.4), (4, 22, 0.45),
                          (37, 29, 0.35), (61, 30, 0.45)]
            self.planet = (59, 9)
            self.hills = [(31, 44.6), (35, 43.6), (38, 43.0), (40, 41.6), (42, 42.8), (50, 43.2), (58, 43.4), (64, 43.8)]
            self.palms = []


PLACES = {art: Place(art) for art in (False, True)}


# ---- the sky: rows counted up from the horizon, from totality to a lighter twilight

SKY_DARK = [(0, '#C8784A'), (3, '#F6B24C'), (5, '#EC8A3C'), (8, '#B04E5E'), (12, '#5E3670'), (17, '#2E2A66'),
            (25, '#1A1E52'), (35, '#0F1440'), (48, '#090C2C')]
SKY_LIT = [(0, '#E8A46C'), (3, '#FFD27A'), (5, '#F8AE5C'), (8, '#D68074'), (12, '#906C98'), (17, '#545C9A'),
           (25, '#34407E'), (35, '#232E68'), (48, '#18204E')]


def sky(pl, x, y, lv):
    """The sky's colour at (x, y) when the light stands at lv. On the face, rows above 28 never change."""
    if not pl.art:
        lv *= smoothstep((y - 27) / 7.0)
    d = pl.hor - y
    return mix(stops_colour(SKY_DARK, d), stops_colour(SKY_LIT, d), lv)


def clock_ground(pl):
    """The sky behind the clock on the face, as stops for the contrast check."""
    return [(y, sky(pl, 32, y, 0.0)) for y in range(0, 30)]


# ---- the eclipse

STREAMERS = [  # (angle in degrees, 0 to the right and counted clockwise, width, length, strength)
    (-32, 11, 10.5, 0.55), (24, 8, 6.0, 0.40), (64, 14, 7.5, 0.42), (150, 10, 12.0, 0.55), (196, 8, 5.0, 0.32),
    (228, 13, 8.0, 0.42), (292, 7, 6.5, 0.30), (112, 6, 4.2, 0.25), (172, 5, 7.0, 0.22)]
PEARL, PEARL_OUT = '#FBF8FF', '#B8C6F2'
ROSE = '#FF6E94'
RIM_ANGLE = 18          # the rosy edge and the diamond ring, in degrees
MOON = '#04050C'


def corona_alpha(pl, x, y, t):
    cx, cy, R = pl.ecl
    dx, dy = x + 0.5 - cx, y + 0.5 - cy
    r = math.hypot(dx, dy)
    u = r - R
    if u < -0.5:
        return 0.0, u, 0.0
    th = math.degrees(math.atan2(dy, dx))
    s = pl.corona
    a = 0.9 * math.exp(-max(u, 0) / (1.1 * s + 0.3)) + 0.36 * math.exp(-max(u, 0) / (3.2 * s))
    for i, (ang, wid, ln, st) in enumerate(STREAMERS):
        d = (th - ang + 180) % 360 - 180
        shim = 1.0 + 0.22 * math.sin(2 * math.pi * (t / TICKS + i * 0.37))
        a += st * shim * math.exp(-(d / wid) ** 2) * math.exp(-max(u, 0) / (ln * s))
    # fine rays: soft noise round the rim, each ray with its own slow shimmer
    ray = 0.5 * (math.sin(math.radians(th) * 13 + 1.3) + math.sin(math.radians(th) * 7 + 0.4))
    shim = 1.0 + 0.25 * math.sin(2 * math.pi * (t / TICKS + th / 90.0))
    a += 0.12 * max(0.0, ray) * shim * math.exp(-max(u, 0) / (4.0 * s))
    return min(1.0, a), u, th


def moon_cover(pl, x, y):
    """How much of pixel (x, y) the Moon's disc covers, 0..1, from 4x4 samples."""
    cx, cy, R = pl.ecl
    n = 0
    for i in range(4):
        for j in range(4):
            if math.hypot(x + (i + 0.5) / 4 - cx, y + (j + 0.5) / 4 - cy) < R:
                n += 1
    return n / 16


def eclipse(f, pl, t, lv):
    cx, cy, R = pl.ecl
    rg = ring(t)
    reach = int(R * 3.2 * pl.corona + 6)
    dr = math.radians(RIM_ANGLE)
    px, py = cx + (R + 0.2) * math.cos(dr), cy + (R + 0.2) * math.sin(dr)
    for y in range(int(cy - reach), int(cy + reach) + 1):
        for x in range(int(cx - reach), int(cx + reach) + 1):
            if (x, y) not in f:
                continue
            a, u, th = corona_alpha(pl, x, y, t)
            under = f[(x, y)]
            if a > 0:
                out = smoothstep(u / (3.5 * pl.corona + 4))
                c = mix(PEARL, PEARL_OUT, 0.55 * out)
                a *= 1 - 0.35 * lv            # the lightening sky drowns the outer corona a little
                under = mix(under, c, a)
                dd = abs((th - RIM_ANGLE + 180) % 360 - 180)
                if u < 1.3 and dd < 34:      # the thin rosy rim
                    under = mix(under, ROSE, 0.85 * (1 - smoothstep((dd - 18) / 16)) * (1 - smoothstep((u - 0.5) / 0.8)))
            cov = moon_cover(pl, x, y)
            if cov > 0:
                under = mix(under, MOON, cov)
            if rg > 0:
                d = math.hypot(x + 0.5 - px, y + 0.5 - py)
                g = rg * (1.2 * math.exp(-(d / 2.1) ** 2) + 0.55 * math.exp(-d / (3.0 + 2.0 * rg)))
                if cov > 0:
                    g *= 1 - 0.85 * cov
                if g > 0.01:
                    under = mix(under, '#FFF8E4', min(1.0, g))
            f[(x, y)] = under


# ---- the far bank, the hills and the palms

def hill_top(pl, x):
    pts = pl.hills
    if x <= pts[0][0]:
        return None
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1]


def far_bank(f, pl, lv):
    H = pl.hor
    for x in range(N):
        top = hill_top(pl, x)
        if top is not None:
            for y in range(int(math.floor(top)), H):
                cover = 1.0 if y >= top else 1 - (top - y)
                c = mix('#2A1E44', '#4C3A62', lv)
                if y < top + 1.2:
                    c = mix(c, '#7A4C66', 0.5)     # the glow's edge along the ridge
                f[(x, y)] = mix(f[(x, y)], c, cover)
        # the low bank of fields under the palms
        for y in (H - 2, H - 1):
            f[(x, y)] = mix(mix('#1C1630', '#33284A', lv), f[(x, y)], 0.25 if y == H - 2 else 0.0)
    for (x, base, h) in pl.palms:
        palm(f, x, base, h, lv)


FRONDS = [(-1.0, -0.15), (-0.85, -0.95), (-0.3, -1.3), (0.35, -1.3), (0.9, -0.9), (1.0, -0.1)]


def palm(f, x, base, h, lv):
    """A date palm in silhouette: a slim leaning trunk and five fronds that arch out and droop."""
    dark = mix('#140E22', '#2A2038', lv)
    lean = 0.16 if x % 2 else -0.14
    for i in range(h):
        f[(round(x + lean * i), base - 1 - i)] = dark
    tx, ty = x + lean * (h - 1), base - h
    reach = 3.2 if h >= 6 else 2.4
    for dx, dy in FRONDS:
        s = 0.0
        while s <= reach:
            f[(round(tx + dx * s), round(ty + dy * s + 0.36 * s * s))] = dark
            s += 0.5


# ---- the river

def river(f, pl, lv, src):
    """The Nile: the horizon's glow mirrored in a gold band under the far bank, darkening towards us, with still bars
    of light whose brightness follows the light, and the far bank's dark reflected softly."""
    H = pl.hor
    bottom = pl.steps[0]
    for y in range(H, bottom):
        j = y - H
        for x in range(N):
            m = sky(pl, x, H - 1 - j * 1.6, lv)
            if j <= 1 and src.get((x, H - 3)) is not None and hill_top(pl, x) is not None:
                m = mix(m, '#2A1E44', 0.35)
            deep = mix('#100C26', '#20244E', lv)
            c = mix(deep, m, 0.85 * math.exp(-j / 5.5))
            if noise(x // 3 + (y % 3), y, 41) < 0.3 and j > 0:
                c = mix(c, '#FFC266', (0.3 + 0.25 * lv) * math.exp(-j / 7.0))
            f[(x, y)] = c


# ---- the temple: lintel, columns, terrace

# Each column's half-width by row from the abacus down: a narrow abacus, the closed papyrus bud swelling from the
# ties and curving in to the abacus, three ties, then the shaft. ART and FACE sizes.
CAPITAL = {True: [2.6, 2.6, 3.1, 3.8, 4.4, 4.8, 4.9, 4.6, 3.9, 3.9, 3.9],
           False: [2.0, 2.0, 2.7, 3.4, 3.9, 3.9, 3.5, 3.0, 3.0]}
CAP_PARTS = {True: (2, 8), False: (2, 7)}       # where the bud starts and the ties start


def col_width(pl, y):
    """The column's half-width at row y: capital, shaft widening a little downwards, a foot that draws in, the base."""
    cap = CAPITAL[pl.art]
    j = y - pl.cap
    if j < len(cap):
        return cap[j]
    left = pl.foot - y
    if left <= 1:
        return pl.colw + 1.4         # the round base
    if left <= 3:
        return pl.colw - 0.3         # the foot draws in above it
    u = j / (pl.foot - pl.cap)
    return pl.colw + 0.5 * u


def column(f, pl, cx, lv, glow_side):
    top, foot = pl.cap, pl.foot
    bud, ties = CAP_PARTS[pl.art]
    ncap = len(CAPITAL[pl.art])
    for y in range(top, foot + 1):
        hw = col_width(pl, y)
        j = y - top
        for x in range(int(math.floor(cx - hw - 1)), int(math.ceil(cx + hw + 1)) + 1):
            dx = x + 0.5 - (cx + 0.5)
            if abs(dx) > hw + 0.01:
                continue
            p = dx / (hw + 0.01)
            # light: the horizon's glow from both sides, stronger on glow_side, a little more low down
            side = p * glow_side
            rim = smoothstep((abs(p) - 0.4) / 0.6)
            step = 1.6 + (2.9 if side > 0 else 1.7) * rim + 0.8 * (y - top) / (foot - top)
            if j < bud:                   # the abacus, its top edge lit from above
                step += 0.9 if j == 0 else -0.2
            elif j < ties:                # the closed bud: lighter on its swelling, darker where it curves in
                step += 0.7 * (j - bud) / (ties - bud) - 0.2
            elif j < ncap:                # three tie bands
                step += -1.0 if (j - ties) % 2 == 0 else 0.5
            elif foot - y > 3:            # the shaft: the bundled stems as faint vertical grooves
                if (x - int(cx)) % 3 == 1:
                    step -= 0.5
            if foot - y <= 1:
                step += 0.5 if foot - y == 1 else -0.2
            step += 0.5 * (vnoise(x, y, 3.0, 11) - 0.5)
            f[(x, y)] = shade(STONE, step + 1.6 * lv)


def lintel(f, pl, lv):
    y0, y1, x0, x1 = pl.lintel
    for y in range(y0, y1 + 1):
        for x in range(max(0, x0), x1 + 1):
            # the broken end: a ragged edge stepping in towards the top
            brk = x1 - (y1 - y) * 0.6 - (2 if y == y0 else 0) - (1 if noise(y, 3, 7) < 0.4 else 0)
            if x > brk:
                continue
            j = y - y0
            step = 2.3 + 0.6 * (x / N)
            if j == 0:
                step += 1.6               # the top edge catches the corona's light
            elif y == y1:
                step -= 1.1               # its underside in shadow
            elif j == (y1 - y0) // 2:
                step -= 0.55              # an abstract band, no carving
            if x >= brk - 0.8:
                step += 1.4               # the broken face turned to the glow
            step += 0.6 * (vnoise(x, y, 3.5, 21) - 0.5)
            f[(x, y)] = shade(STONE, step + 1.6 * lv)


def terrace(f, pl, lv):
    tops = pl.steps
    for y in range(tops[0], N):
        i = max(k for k, s in enumerate(tops) if s <= y)
        j = y - tops[i]
        for x in range(N):
            step = 2.2 + 0.5 * i + 0.4 * (vnoise(x, y, 4.0, 31) - 0.5)
            if j == 0:
                step += 1.4               # each step's lit nosing
            elif j == 1:
                step -= 0.7               # its riser in shade
            if j > 1 and noise(x // 5 + i * 7, i, 33) < 0.5 and (x + i * 3) % 6 == 0:
                step -= 0.5               # faint joints between the flags, each course its own
            f[(x, y)] = shade(FLOOR, step + 1.5 * lv)


# ---- the felucca

SAIL = ["......w",
        ".....ww",
        "....www",
        "....www",
        "...wwww",
        "...wwww",
        "..wwwwW",
        "..wwwwW",
        ".wwwwwW",
        ".wwwwwW",
        "wwwwwWW",
        "wwwwwWW"]
SAIL_SMALL = ["....w",
              "...ww",
              "...ww",
              "..www",
              "..wwW",
              ".wwwW",
              ".wwwW",
              "wwwWW",
              "wwwWW"]
HULL_SMALL = ["p.....pp",
              "pppppppp",
              ".hhhhhh."]
HULL = ["p........pp",
        "ppppppppppp",
        ".hhhhhhhhh."]


def felucca(f, pl, t, lv):
    bx, by = pl.boat
    bob = 0.35 * math.sin(2 * math.pi * t / TICKS)
    rows, hull_rows = (SAIL, HULL) if pl.art else (SAIL_SMALL, HULL_SMALL)
    sail_lit, sail_shade = mix('#D6CCE6', '#FFF6E6', lv), mix('#9E92BE', '#D8C8D8', lv)
    hull = mix('#2A1A28', '#4A2E30', lv)
    cover = pk.part_cover(rows, {'w': sail_lit, 'W': sail_shade}, bx + 2, by - len(rows) - 1 + bob)
    pk.lay_part(f, cover)
    pk.lay_part(f, pk.part_cover(hull_rows, {'h': hull, 'p': mix('#6C7AA6', '#A8BCDC', lv)}, bx - 0.5, by - 2 + bob))
    # its reflection: a broken pale streak under the hull
    for i in range(2, len(hull_rows[1]) - 1):
        q = (int(bx + i), int(by + 2 + (i % 3 == 0)))
        if q in f:
            f[q] = mix(f[q], sail_shade, 0.28)


# ---- the people and the donkey

# Small figures facing right, looking up at the sky. H hair, S skin, s skin in shade, A-D clothes, L legs, G the
# glasses' dark lens, g their pale card, P the hand with the card held low.
PEOPLE_SKIN = {'S': ('#9A6448', '#C08A64'), 's': ('#6A4036', '#8E604C'), 'H': ('#140E18', '#2A1E24'),
               'G': ('#06060A', '#0C0C12'), 'g': ('#B89A48', '#E8C460'), 'L': ('#1E1A2C', '#383048')}
CLOTHES = {'point': ('#3A6A9C', '#5E94C8'), 'look': ('#9A3E3C', '#C8604E'), 'child': ('#B88C2C', '#E0B848'),
           'look2': ('#2E7A6C', '#4CA690')}

FIG = {
    'look': [".HH..",
             "HHSS.",
             "HSSs.",
             ".AA..",
             "AAAA.",
             "AAAP.",
             ".AA..",
             ".L.L."],
    'look_g': [".HH..",
               "HHgG.",
               "HSSs.",
               ".AA..",
               "AAAA.",
               "AAAS.",
               ".AA..",
               ".L.L."],
    'point': [".HH...S",
              "HHSS.A.",
              "HSSsA..",
              ".AAA...",
              "AAAA...",
              "AAAP...",
              ".AA....",
              ".L.L..."],
    'child': [".HH.",
              "HHS.",
              ".AA.",
              "AAAP",
              ".AA.",
              ".LL."],
    'child_g': [".HH.",
                "HgG.",
                ".AA.",
                "AAAS",
                ".AA.",
                ".LL."],
}


def person(f, x, y, kind, glasses, lv):
    """A person standing with their feet on row y, at column x."""
    shape = kind.rstrip('2')
    if shape == 'point' and glasses:
        shape = 'look'
    rows = FIG[shape + ('_g' if glasses else '')] if shape in ('look', 'child') else FIG[shape]
    legend = {k: mix(a, b, lv) for k, (a, b) in PEOPLE_SKIN.items()}
    a, b = CLOTHES[kind]
    legend['A'] = mix(a, b, lv)
    legend['P'] = legend['g']
    if kind == 'look2':
        legend['H'] = mix('#4A2A24', '#6E4434', lv)      # a brown headscarf
    pk.sprite(f, x, y - len(rows) + 1, rows, legend)


# The donkey, facing right: G grey coat, g its shade, W pale muzzle and belly, K dark (hooves, eye, mane, ear tips),
# E the ears.
DONKEY = {
    'sleep': [".................",
              ".........EE......",
              "....gGGGg..EKG...",
              "..gGGGGGGGgKGGG..",
              ".tGGGGGGGGGGGGGG.",
              ".gGGGGGGGGGGgGGWW",
              "..gWWWWWWgg.gWWWW",
              "..KK.KK.........."],
    'wake': ["............E.",
             "...........EE.",
             "...........KGG",
             "...gGGGGGgKGGG",
             ".tGGGGGGGGGGWW",
             ".gGGGGGGGGGgWK",
             "..gWWWWWWGg...",
             "..KK.KK.gg...."],
    'kneel': ["..........E...",
              "..........EE..",
              "..........KGG.",
              "..........KGGG",
              ".tgGGGGGGGGGWW",
              ".tGGGGGGGGgGWK",
              "..gGGGGGWg.g..",
              "..gWWWWg.l.l..",
              "...l..l.KK.K.."],
    'stand': ["...........E.E",
              "...........EE.",
              "..........KGGG",
              ".t.gGGGGGKGGWW",
              ".tGGGGGGGGgGWK",
              "..GGGGGGGGg...",
              "..gWWWWWWg....",
              "..l.l..l.l....",
              "..l.l..l.l....",
              "..K.K..K.K...."],
    'puzzle': ["..........E...",
               "..........E.E.",
               "..........KGGG",
               ".t.gGGGGGKGGGW",
               ".tGGGGGGGGgGWK",
               "..GGGGGGGGg...",
               "..gWWWWWWg....",
               "..l.l..l.l....",
               "..l.l..l.l....",
               "..K.K..K.K...."],
}
DONKEY_COL = {'G': ('#5E5664', '#8A7E84'), 'g': ('#3A3444', '#5E5462'), 'W': ('#A89CA4', '#D8CCC8'),
              'K': ('#120E18', '#221A24'), 'E': ('#4A4252', '#706670'), 't': ('#3A3444', '#5E5462'),
              'l': ('#4A4252', '#706670')}


def donkey_pose(t):
    """The donkey's pose at tick t; it changes on even ticks only."""
    t = t - t % 2
    if t < 12 or t >= 28:
        return 'sleep'
    if t < 14:
        return 'wake'
    if t < 16:
        return 'kneel'
    if t < 18:
        return 'stand'
    if t < 22:
        return 'puzzle'
    if t < 24:
        return 'stand'
    if t < 26:
        return 'kneel'
    return 'wake'


def donkey(f, pl, t, lv):
    x, y = pl.donkey
    rows = DONKEY[donkey_pose(t)]
    legend = {k: mix(a, b, lv) for k, (a, b) in DONKEY_COL.items()}
    pk.sprite(f, x, y - len(rows) + 1, rows, legend)


def glasses_on(t, i):
    """Does person i wear the glasses at tick t? They change on odd ticks only, one after another."""
    t = t - (t + 1) % 2
    return 11 + 2 * i <= t < 19 + 2 * i


# ---- a frame

def sky_frame(pl, lv):
    f = {}
    for y in range(N):
        for x in range(N):
            f[(x, y)] = sky(pl, x, y, lv)
    return f


def stars(f, pl, lv):
    fade = 1 - smoothstep(lv / 0.55)
    for (x, y, b) in pl.stars:
        if (x, y) in f:
            f[(x, y)] = mix(f[(x, y)], '#F4F2FF', b * fade * 0.85)
    px, py = pl.planet
    for q, s in (((px, py), 1.0), ((px + 1, py), 0.75), ((px, py + 1), 0.75), ((px + 1, py + 1), 0.55)):
        f[q] = mix(f[q], '#FFF4DA', s * (1 - 0.6 * smoothstep(lv / 0.8)))


def frame(t, art):
    pl = PLACES[art]
    lv = light(t)
    f = sky_frame(pl, lv)
    stars(f, pl, lv)
    eclipse(f, pl, t, lv)
    far_bank(f, pl, lv)
    src = dict(f)
    river(f, pl, lv, src)
    felucca(f, pl, t, lv)
    for i, cx in enumerate(pl.cols):
        column(f, pl, cx, lv, 1)
    lintel(f, pl, lv)
    terrace(f, pl, lv)
    donkey(f, pl, t, lv)
    for i, (x, y, kind) in enumerate(pl.people):
        person(f, x, y, kind, glasses_on(t, i), lv)
    f = {q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}
    if not art:
        f0 = STILL.get('face')
        if f0 is not None:
            for q in f:
                if near_calm(*q):
                    f[q] = f0[q]
    return f


STILL = {}


def compose(art):
    if not art:
        STILL['face'] = frame(0, False)
    ticks = {}
    out = []
    for k in range(FRAMES):
        t = beat(k)
        if t not in ticks:
            ticks[t] = frame(t, art)
        out.append(ticks[t])
    return out


def paint(v):
    pk.press(v, compose(v.art), 'eclipse')


if __name__ == '__main__':
    pl = PLACES[False]
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'totality': clock_ground(pl)},
                                 keep=[sky(pl, 32, y, 0.0) for y in range(30)] + [MOON, PEARL])
    pk.finish(problems, code)
